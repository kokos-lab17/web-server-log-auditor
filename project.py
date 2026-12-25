import re
import sys
from collections import Counter


def main():
    if len(sys.argv) == 2:
        name = sys.argv[1]
        threshold = 5
    elif len(sys.argv) == 3:
        name = sys.argv[1]
        try:
            threshold = int(sys.argv[2])
        except ValueError:
            sys.exit("threshold must be an integer")
    else:
        sys.exit("usage: python project.py file_name [threshold]")

    record = parse_file(name)
    sus_ip = sus_ips(record, threshold)
    metrics, end = total_metrics(record)

    print("========================================")
    print("        WEB SERVER LOG AUDIT REPORT")
    print("========================================")
    print(f"Log File: {name}")
    print(f"Total Lines Processed : {metrics['total_requests']}")
    print()
    print("[ SYSTEM HEALTH ]")
    print(f"- Total Valid Requests : {metrics['total_requests']}")
    print(f"- Unique Visitors (IPs): {metrics['unique_ips']}")
    print(f"- Total Errors (4xx/5xx): {metrics['count_error']} ({metrics['error_rate']:.2f}%)")
    print()
    print("[ TOP ENDPOINTS ]")
    for i, (endpoint_name, count) in enumerate(end.items(), start=1):
        print(f"{i}. {endpoint_name}    - {count} hits")
    print()
    print(" [ SECURITY ALERTS ]")
    print(f"(!) Threshold: {threshold} failed attempts")
    for key, value in sus_ip.items():
        print(f"- {key} : {value} failed attempts (FLAGGED)")


def parse_file(name):
    group_list = []
    try:
        with open(name) as file:
            for line in file:
                if record := parse_line(line):
                    group_list.append(record)
        return group_list
    except FileNotFoundError:
        sys.exit(f"File not found: {name}")


def parse_line(line):
    pattern = r'^(\S+) - - .+ \"(GET|POST|PUT|DELETE) (\S+) HTTP/.+\" (\d{3})'
    if match := re.search(pattern, line):
        return {
            "ip": match.group(1),
            "method": match.group(2),
            "endpoint": match.group(3),
            "status_code": match.group(4),
        }
    return None


def sus_ips(group, threshold=5):
    error = {}
    for grp in group:
        # 4xx and 5xx HTTP response codes
        if 400 <= int(grp["status_code"]) < 600:
            error[grp["ip"]] = error.get(grp["ip"], 0) + 1

    return {key: value for key, value in error.items() if value >= threshold}


def total_metrics(group):
    total_requests = len(group)
    count_error = 0
    unique_ips = set()

    for grp in group:
        unique_ips.add(grp["ip"])
        code = int(grp["status_code"])
        if 400 <= code < 600:
            count_error += 1

    error_rate = (count_error / total_requests * 100) if total_requests > 0 else 0.0

    status_counts = Counter(grp["endpoint"] for grp in group)
    end = dict(status_counts.most_common(3))

    metrics = {
        "total_requests": total_requests,
        "count_error": count_error,
        "error_rate": error_rate,
        "unique_ips": len(unique_ips),
    }
    return metrics, end


if __name__ == "__main__":
    main()