from project import parse_line, sus_ips, total_metrics

def main():
    test_parse_line()
    test_sus_ips()
    test_total_metrics()

def test_parse_line ():
    assert parse_line('192.168.1.50 - - [26/Aug/2026:14:05:22 +0000] "POST /login HTTP/1.1" 401 128')=={"ip": "192.168.1.50", "method": "POST", "endpoint": "/login", "status_code": "401"}
    assert parse_line("not a valid log line")== None

def test_sus_ips ():
    assert sus_ips([{"ip": "192.168.1.50", "method": "POST", "endpoint": "/login", "status_code": "401"}])=={}
    assert sus_ips([{"ip": "192.168.1.50", "status_code": "401"}]) == {}

    flagged_records = [
        {"ip": "192.168.1.105", "status_code": "401"},
        {"ip": "192.168.1.105", "status_code": "401"},
        {"ip": "192.168.1.105", "status_code": "401"},
        {"ip": "192.168.1.105", "status_code": "401"},
        {"ip": "192.168.1.105", "status_code": "401"},
        {"ip": "192.168.1.105", "status_code": "401"},
        {"ip": "10.0.0.5", "status_code": "401"},
    ]
    assert sus_ips(flagged_records) == {"192.168.1.105": 6}

def test_total_metrics ():
    assert total_metrics([{"ip": "192.168.1.50", "method": "POST", "endpoint": "/login", "status_code": "401"}])==({"total_requests": 1, "count_error": 1,
               "error_rate": 100, "unique_ips": 1}, {"/login" : 1 })


