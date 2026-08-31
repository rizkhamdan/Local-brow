import socket

HOST = 'www.gnu.org' # local || LAN
PORT = 80 # private.ports -- 94, 9400, 10940, 9494


client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


try:
	client_socket.connect((HOST, PORT))
	print(f"Connected ({HOST}:{PORT})")

	http_request = (
		"GET / HTTP/1.1\r\n"
		f"HOST: {HOST}:{PORT}\r\n"
		"User-Agent: JustSend/1.0\r\n"
		"Accept: */*\r\n"
		"Connection: close\r\n"
		"\r\n"
	)

	client_socket.sendall(http_request.encode('utf-8'))

	response = b""
	while True:
		data = client_socket.recv(1024)
		if not data:
			break
		response += data
	
	print("\n ## Response ##")
	print(response.decode('utf-8'))

finally:
	client_socket.close()

