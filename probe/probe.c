/*
 * probe.c - single-file, read-only execution probe for the D40f-G9 research.
 *
 * Purpose: once any legitimate shell or execution path exists, this answers the
 * Goal A questions that are currently unmeasurable, and then proves a listening
 * socket can work. It reads only /proc and /sys and the kernel's own interfaces.
 * It never writes, never forks a child, never scans the network and never opens
 * a file for writing.
 *
 * Deliberate constraints, so that one binary works on either ABI:
 *   - C99, POSIX.1-2008 only. No linux-specific headers, no glibc extensions, no threads.
 *   - Every libc symbol used is present in both musl and glibc.
 *   - No external dependencies; one translation unit; static link expected.
 *
 * Build: see build.sh (must be built as a static binary; see README).
 *
 * Modes:
 *   probe            print the report (default)
 *   probe --serve    serve GET /health and GET / on 127.0.0.1:8080
 *   probe --serve PORT
 *   probe --bind ADDR        bind to ADDR instead of 127.0.0.1
 *   probe --addrs            include interface addresses (off by default)
 *   probe --json             report as one JSON object
 */

#define _POSIX_C_SOURCE 200809L

#include <arpa/inet.h>
#include <dirent.h>
#include <errno.h>
#include <ifaddrs.h>
#include <net/if.h>
#include <netinet/in.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/time.h>
#include <sys/types.h>
#include <sys/utsname.h>

/* IFF_UP is hidden by strict POSIX feature macros in glibc; the value is
 * fixed for every Linux ABI, so define it only when the libc did not. */
#ifndef IFF_UP
#define IFF_UP 0x1u
#endif
#include <time.h>
#include <unistd.h>

#if defined(__GLIBC__)
#define PROBE_ABI "glibc"
#elif defined(__linux__)
#define PROBE_ABI "musl-or-other"
#else
#define PROBE_ABI "unknown"
#endif

static int opt_addrs = 0;
static int opt_json = 0;

/* ---- small helpers ------------------------------------------------------ */

static void json_escape(const char *in, char *out, size_t cap)
{
    size_t o = 0;
    for (size_t i = 0; in[i] != '\0' && o + 7 < cap; i++) {
        unsigned char c = (unsigned char)in[i];
        if (c == '"' || c == '\\') {
            out[o++] = '\\';
            out[o++] = (char)c;
        } else if (c == '\n') {
            out[o++] = '\\';
            out[o++] = 'n';
        } else if (c == '\t') {
            out[o++] = '\\';
            out[o++] = 't';
        } else if (c < 0x20) {
            o += (size_t)snprintf(out + o, cap - o, "\\u%04x", c);
        } else {
            out[o++] = (char)c;
        }
    }
    out[o] = '\0';
}

/* Print the first line of a file, or "(unavailable)". */
static void print_first_line(const char *path, const char *label)
{
    FILE *f = fopen(path, "r");
    char line[512];
    if (f == NULL) {
        printf("%s=(unavailable)\n", label);
        return;
    }
    if (fgets(line, sizeof line, f) == NULL) {
        printf("%s=(empty)\n", label);
        fclose(f);
        return;
    }
    fclose(f);
    line[strcspn(line, "\n")] = '\0';
    printf("%s=%s\n", label, line);
}

/* Echo selected keys from /proc/meminfo. */
static void print_meminfo(void)
{
    static const char *keys[] = {"MemTotal", "MemFree", "MemAvailable",
                                 "Buffers", "Cached", "SwapTotal"};
    FILE *f = fopen("/proc/meminfo", "r");
    char line[512];
    size_t i;
    int found[6];

    for (i = 0; i < sizeof keys / sizeof keys[0]; i++)
        found[i] = 0;
    if (f == NULL) {
        printf("mem.error=unavailable\n");
        return;
    }
    while (fgets(line, sizeof line, f) != NULL) {
        for (i = 0; i < sizeof keys / sizeof keys[0]; i++) {
            size_t n = strlen(keys[i]);
            if (strncmp(line, keys[i], n) == 0 && line[n] == ':') {
                line[strcspn(line, "\n")] = '\0';
                printf("mem.%s=%s\n", keys[i], line + n + 2);
                found[i] = 1;
            }
        }
    }
    fclose(f);
    for (i = 0; i < sizeof keys / sizeof keys[0]; i++)
        if (!found[i])
            printf("mem.%s=(absent)\n", keys[i]);
}

/* Count entries in /sys/devices/system/cpu matching "cpu<N>". */
static int count_cpu_dirs(void)
{
    DIR *d = opendir("/sys/devices/system/cpu");
    struct dirent *e;
    int n = 0;
    if (d == NULL)
        return -1;
    while ((e = readdir(d)) != NULL) {
        if (strncmp(e->d_name, "cpu", 3) == 0 && e->d_name[3] >= '0' &&
            e->d_name[3] <= '9')
            n++;
    }
    closedir(d);
    return n;
}

/* Print cpu model lines from /proc/cpuinfo without dumping the whole file. */
static void print_cpu_traits(void)
{
    FILE *f = fopen("/proc/cpuinfo", "r");
    char line[1024];
    int printed_part = 0, printed_impl = 0, printed_arch = 0, printed_features = 0;

    if (f == NULL) {
        printf("cpu.error=unavailable\n");
        return;
    }
    while (fgets(line, sizeof line, f) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        if (!printed_part && strncmp(line, "model name", 10) == 0) {
            printf("cpu.model_name=%s\n", strchr(line, ':') ? strchr(line, ':') + 2 : line);
            printed_part = 1;
        } else if (!printed_impl && strncmp(line, "CPU implementer", 15) == 0) {
            printf("cpu.implementer=%s\n", strchr(line, ':') ? strchr(line, ':') + 2 : line);
            printed_impl = 1;
        } else if (!printed_arch && strncmp(line, "CPU architecture", 16) == 0) {
            printf("cpu.architecture=%s\n", strchr(line, ':') ? strchr(line, ':') + 2 : line);
            printed_arch = 1;
        } else if (!printed_features && strncmp(line, "Features", 8) == 0) {
            printf("cpu.features=%s\n", strchr(line, ':') ? strchr(line, ':') + 2 : line);
            printed_features = 1;
        }
    }
    fclose(f);
}

static void print_mounts(void)
{
    FILE *f = fopen("/proc/self/mounts", "r");
    char line[512], dev[256], mnt[256], type[128];
    if (f == NULL) {
        printf("mount.error=unavailable\n");
        return;
    }
    /* Line at a time: a short or malformed line must not silently truncate the
     * rest of the table, which a single fscanf loop would do. */
    while (fgets(line, sizeof line, f) != NULL) {
        if (sscanf(line, "%255s %255s %127s", dev, mnt, type) == 3) {
            printf("mount=%s|%s|%s\n", dev, mnt, type);
        } else {
            printf("mount.unparsed=1\n");
        }
    }
    fclose(f);
}

static void print_ifaces(void)
{
    struct ifaddrs *list = NULL, *p;
    if (getifaddrs(&list) != 0) {
        printf("net.error=%s\n", strerror(errno));
        return;
    }
    for (p = list; p != NULL; p = p->ifa_next) {
        char addr[INET6_ADDRSTRLEN + 8] = "-";
        if (p->ifa_addr == NULL || p->ifa_name == NULL)
            continue;
        if (p->ifa_addr->sa_family == AF_INET && opt_addrs) {
            struct sockaddr_in *s = (struct sockaddr_in *)(void *)p->ifa_addr;
            snprintf(addr, sizeof addr, "%s", inet_ntop(AF_INET, &s->sin_addr, addr, sizeof addr));
        } else if (p->ifa_addr->sa_family == AF_INET6 && opt_addrs) {
            struct sockaddr_in6 *s6 = (struct sockaddr_in6 *)(void *)p->ifa_addr;
            snprintf(addr, sizeof addr, "%s", inet_ntop(AF_INET6, &s6->sin6_addr, addr, sizeof addr));
        } else if (p->ifa_addr->sa_family != AF_INET && p->ifa_addr->sa_family != AF_INET6) {
            continue;
        }
        printf("iface=%s|family=%s|flags=0x%x|up=%d|addr=%s\n", p->ifa_name,
               p->ifa_addr->sa_family == AF_INET ? "inet" : "inet6",
               (unsigned)p->ifa_flags, (p->ifa_flags & IFF_UP) ? 1 : 0, addr);
    }
    freeifaddrs(list);
}

/* ---- report ------------------------------------------------------------- */

static void report(void)
{
    struct utsname u;
    long ncpu = sysconf(_SC_NPROCESSORS_ONLN);
    int cpu_dirs = count_cpu_dirs();

    if (uname(&u) == 0) {
        printf("sys.sysname=%s\n", u.sysname);
        printf("sys.nodename=%s\n", u.nodename);
        printf("sys.release=%s\n", u.release);
        printf("sys.version=%s\n", u.version);
        printf("sys.machine=%s\n", u.machine);
    } else {
        printf("sys.error=%s\n", strerror(errno));
    }
    printf("probe.compiled_abi=%s\n", PROBE_ABI);
    printf("probe.pointer_bits=%d\n", (int)(sizeof(void *) * 8));
#if defined(__aarch64__)
    printf("probe.built_for=aarch64\n");
#elif defined(__arm__)
    printf("probe.built_for=arm32\n");
#else
    printf("probe.built_for=other\n");
#endif
    printf("probe.page_size=%ld\n", sysconf(_SC_PAGESIZE));
    printf("probe.ncpu_online=%ld\n", ncpu);
    printf("probe.ncpu_sysfs=%d\n", cpu_dirs);
    printf("probe.pid=%ld\n", (long)getpid());
    printf("probe.uid=%ld\n", (long)getuid());
    printf("probe.euid=%ld\n", (long)geteuid());

    print_first_line("/proc/uptime", "time.uptime");
    print_first_line("/proc/loadavg", "time.loadavg");
    print_first_line("/sys/firmware/devicetree/base/model", "fdt.model");
    print_first_line("/sys/firmware/devicetree/base/compatible", "fdt.compatible");
    print_first_line("/proc/device-tree/model", "fdt.model_alt");

    print_cpu_traits();
    print_meminfo();
    print_mounts();
    print_ifaces();
}

/* ---- single-shot health server ----------------------------------------- */

/* True when the request-target is exactly `path`, optionally followed by a query
 * string. A plain prefix test made /healthz and /health/info answer 200 too. */
static int path_is(const char *target, const char *path)
{
    size_t n = strlen(path);
    if (strncmp(target, path, n) != 0)
        return 0;
    switch (target[n]) {
    case ' ':
    case '\r':
    case '\n':
    case '\0':
    case '?':
        return 1;
    default:
        return 0;
    }
}

static void serve(const char *bind_addr, int port)
{
    int ls, one = 1;
    struct sockaddr_in sa;

    memset(&sa, 0, sizeof sa);
    sa.sin_family = AF_INET;
    sa.sin_port = htons((unsigned short)port);
    if (inet_pton(AF_INET, bind_addr, &sa.sin_addr) != 1) {
        fprintf(stderr, "probe: bad bind address\n");
        exit(2);
    }
    ls = socket(AF_INET, SOCK_STREAM, 0);
    if (ls < 0) {
        fprintf(stderr, "probe: socket: %s\n", strerror(errno));
        exit(2);
    }
    setsockopt(ls, SOL_SOCKET, SO_REUSEADDR, &one, sizeof one);
    if (bind(ls, (struct sockaddr *)&sa, sizeof sa) != 0) {
        fprintf(stderr, "probe: bind: %s\n", strerror(errno));
        exit(2);
    }
    if (listen(ls, 4) != 0) {
        fprintf(stderr, "probe: listen: %s\n", strerror(errno));
        exit(2);
    }
    printf("probe.serving=%s:%d\n", bind_addr, port);
    fflush(stdout);

    for (;;) {
        int c = accept(ls, NULL, NULL);
        char req[1024];
        ssize_t n;
        const char *body;
        const char *status;
        char bodybuf[256];
        char json[512];
        FILE *f;
        double up = 0.0;
        int head_len_override = -1;
        long avail = -1;
        int ncpu = (int)sysconf(_SC_NPROCESSORS_ONLN);

        if (c < 0) {
            if (errno == EINTR)
                continue;
            break;
        }
        {
            /* A single-threaded server must not be held open by a client that
             * connects and never sends, so read with a bounded deadline and
             * stop as soon as the request headers are complete. */
            struct timeval tv;
            size_t used = 0;
            tv.tv_sec = 5;
            tv.tv_usec = 0;
            (void)setsockopt(c, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof tv);
            for (;;) {
                ssize_t got;
                if (used >= sizeof req - 1)
                    break;
                got = read(c, req + used, sizeof req - 1 - used);
                if (got <= 0)
                    break;
                used += (size_t)got;
                req[used] = '\0';
                if (strstr(req, "\r\n\r\n") != NULL || strstr(req, "\n\n") != NULL)
                    break;
            }
            n = (ssize_t)used;
        }
        if (n <= 0) {
            close(c);
            continue;
        }

        f = fopen("/proc/uptime", "r");
        if (f != NULL) {
            if (fscanf(f, "%lf", &up) != 1)
                up = 0.0;
            fclose(f);
        }
        f = fopen("/proc/meminfo", "r");
        if (f != NULL) {
            char line[256];
            while (fgets(line, sizeof line, f) != NULL) {
                if (strncmp(line, "MemAvailable:", 13) == 0) {
                    long kb = 0;
                    if (sscanf(line + 13, "%ld", &kb) == 1)
                        avail = kb;
                    break;
                }
            }
            fclose(f);
        }

        {
            int is_head = (strncmp(req, "HEAD ", 5) == 0);
            const char *m = req;

            if (is_head)
                m = req + 5;
            else if (strncmp(req, "GET ", 4) == 0)
                m = req + 4;

            if (path_is(m, "/health")) {
                status = "200 OK";
                /* MemAvailable arrived in Linux 3.14; a 3.x-era vendor kernel
                 * may not have it, and -1 is not a memory size. */
                if (avail < 0)
                    snprintf(bodybuf, sizeof bodybuf,
                             "{\"probe\":\"ok\",\"uptime_s\":%.0f,\"cpus\":%d,\"mem_available_kb\":null}",
                             up, ncpu);
                else
                    snprintf(bodybuf, sizeof bodybuf,
                             "{\"probe\":\"ok\",\"uptime_s\":%.0f,\"cpus\":%d,\"mem_available_kb\":%ld}",
                             up, ncpu, avail);
                body = is_head ? "" : bodybuf;
                head_len_override = (int)strlen(bodybuf);
            } else if (path_is(m, "/")) {
                status = "200 OK";
                snprintf(json, sizeof json, "%s", "{\"probe\":\"ok\",\"endpoints\":[\"/health\"]}");
                body = is_head ? "" : json;
                head_len_override = (int)strlen(json);
            } else {
                status = "404 Not Found";
                body = is_head ? "" : "{\"error\":\"not found\"}";
                head_len_override = (int)strlen("{\"error\":\"not found\"}");
            }
        }

        {
            char head[256];
            char sendbuf[768];
            int len = snprintf(head, sizeof head,
                               "HTTP/1.1 %s\r\nContent-Type: application/json\r\n"
                               "Content-Length: %d\r\nConnection: close\r\n\r\n",
                               status, head_len_override >= 0 ? head_len_override : (int)strlen(body));
            if (len > 0 && (size_t)len + strlen(body) < sizeof sendbuf) {
                memcpy(sendbuf, head, (size_t)len);
                memcpy(sendbuf + len, body, strlen(body));
                (void)write(c, sendbuf, (size_t)len + strlen(body));
            }
        }
        close(c);
    }
    close(ls);
}

int main(int argc, char **argv)
{
    const char *bind_addr = "127.0.0.1";
    int port = 8080;
    int do_serve = 0;
    int i;

    signal(SIGPIPE, SIG_IGN);
    for (i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--serve") == 0) {
            do_serve = 1;
            if (i + 1 < argc && argv[i + 1][0] >= '0' && argv[i + 1][0] <= '9')
                port = atoi(argv[++i]);
        } else if (strcmp(argv[i], "--bind") == 0 && i + 1 < argc) {
            bind_addr = argv[++i];
        } else if (strcmp(argv[i], "--addrs") == 0) {
            opt_addrs = 1;
        } else if (strcmp(argv[i], "--json") == 0) {
            opt_json = 1;
        } else if (strcmp(argv[i], "--help") == 0) {
            printf("usage: probe [--serve [PORT]] [--bind ADDR] [--addrs] [--json]\n");
            return 0;
        } else {
            fprintf(stderr, "probe: unknown argument %s\n", argv[i]);
            return 2;
        }
    }
    if (opt_json) {
        /* JSON mode is intentionally minimal: the text report is canonical. */
        struct utsname u;
        char model[256] = "";
        FILE *f;
        if (uname(&u) != 0)
            return 2;
        f = fopen("/proc/device-tree/model", "r");
        if (f != NULL) {
            size_t got = fread(model, 1, sizeof model - 1, f);
            model[got] = '\0';
            fclose(f);
        }
        printf("{\"sys\":{\"sysname\":\"%s\",\"release\":\"%s\",\"machine\":\"%s\"},"
               "\"abi\":\"%s\",\"bits\":%d,\"cpus\":%ld,\"model\":\"",
               u.sysname, u.release, u.machine, PROBE_ABI, (int)(sizeof(void *) * 8),
               sysconf(_SC_NPROCESSORS_ONLN));
        {
            char esc[512];
            json_escape(model, esc, sizeof esc);
            printf("%s", esc);
        }
        printf("\"}\n");
        return 0;
    }
    if (do_serve) {
        serve(bind_addr, port);
        return 0;
    }
    report();
    return 0;
}
