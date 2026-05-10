# List of servers
servers = ["Server1", "Server2", "Server3"]

# Client requests
requests = ["Req1", "Req2", "Req3", "Req4", "Req5"]

# Round Robin Load Balancing
for i, req in enumerate(requests):
    server = servers[i % len(servers)]
    print(req, "handled by", server)