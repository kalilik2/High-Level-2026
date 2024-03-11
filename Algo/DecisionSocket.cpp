#include "DecisionSocket.h"

#include <iostream>

using namespace std;

DecisionSocket::DecisionSocket() {
  WSADATA wsaData;
  int iResult;

  // Initialize Winsock
  cout << "WSA Start up" << endl;
  iResult = WSAStartup(MAKEWORD(2, 2), &wsaData);
  if (iResult != 0) {
    throw runtime_error("WSAStartup failed");
  }

  struct addrinfo *result = NULL, *ptr = NULL, hints;

  ZeroMemory(&hints, sizeof(hints));
  hints.ai_family = AF_INET;
  hints.ai_socktype = SOCK_STREAM;
  hints.ai_protocol = IPPROTO_TCP;
  hints.ai_flags = AI_PASSIVE;

  cout << "get address info" << endl;
  // Resolve the local address and port to be used by the server
  iResult = getaddrinfo(NULL, DEFAULT_PORT, &hints, &result);
  if (iResult != 0) {
    WSACleanup();
    throw runtime_error("getaddrinfo failed");
  }

  cout << "setup socket" << endl;
  ListenSocket_ = INVALID_SOCKET;
  ListenSocket_ =
      socket(result->ai_family, result->ai_socktype, result->ai_protocol);

  if (ListenSocket_ == INVALID_SOCKET) {
    freeaddrinfo(result);
    WSACleanup();
    throw runtime_error("Error at socket");
  }

  // Setup the TCP listening socket
  cout << "binding socket" << endl;
  iResult = bind(ListenSocket_, result->ai_addr, (int)result->ai_addrlen);
  if (iResult == SOCKET_ERROR) {
    freeaddrinfo(result);
    closesocket(ListenSocket_);
    WSACleanup();
    throw runtime_error("bind failed with error");
  }

  freeaddrinfo(result);

  cout << "socket listening" << endl;
  if (listen(ListenSocket_, SOMAXCONN) == SOCKET_ERROR) {
    closesocket(ListenSocket_);
    WSACleanup();
    throw runtime_error("Listen failed with error");
  }
}

void DecisionSocket::ConnectSocket() {
  cout << "waiting for connection" << endl;
  ClientSocket_ = accept(ListenSocket_, NULL, NULL);
  if (ClientSocket_ == INVALID_SOCKET) {
    closesocket(ListenSocket_);
    WSACleanup();
    throw runtime_error("accept failed");
  }
  cout << "connected" << endl;
}

void DecisionSocket::SendAction(int action) const {
  char recvbuf[DEFAULT_BUFLEN];
  int iResult, iSendResult;
  int recvbuflen = DEFAULT_BUFLEN;
  // Receive until the peer shuts down the connection
  do {
    iResult = recv(ClientSocket_, recvbuf, recvbuflen, 0);
    if (iResult > 0) {
      printf("Bytes received: %d\n", iResult);

      // Echo the buffer back to the sender
      iSendResult = send(ClientSocket_, recvbuf, iResult, 0);
      if (iSendResult == SOCKET_ERROR) {
        closesocket(ClientSocket_);
        WSACleanup();
        throw runtime_error("send failed");
      }
      printf("Bytes sent: %d\n", iSendResult);
    } else if (iResult == 0)
      printf("Connection closing...\n");
    else {
      printf("recv failed: %d\n", WSAGetLastError());
      closesocket(ClientSocket_);
      WSACleanup();
      throw runtime_error("recv failed");
    }

  } while (iResult > 0);
}

int main() {
  cout << "Decision Socket Started" << endl;
  DecisionSocket sock;
  sock.ConnectSocket();
  sock.SendAction(3);
  return 0;
}