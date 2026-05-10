from xmlrpc.server import SimpleXMLRPCServer
import math

# Function to calculate factorial
def factorial(n):
    return math.factorial(n)

# Create server
server = SimpleXMLRPCServer(("localhost", 8000))
print("Server running on port 8000...")

# Register function
server.register_function(factorial, "factorial")

# Start server
server.serve_forever()