#include "DecisionSocketLinux.h"

#include <netinet/in.h>
#include <sys/socket.h>
#include <unistd.h>

#include <iostream>
#include <string>
#include <vector>

DecisionSocketLinux::DecisionSocketLinux() {
  std::cout << "Setting up socket" << std::endl;
  serverSocket = socket(AF_INET, SOCK_STREAM, 0);
  sockaddr_in serverAddress;
  serverAddress.sin_family = AF_INET;
  serverAddress.sin_port = htons(kPort);
  serverAddress.sin_addr.s_addr = INADDR_ANY;
  std::cout << "Binding socket" << std::endl;
  bind(serverSocket, (struct sockaddr*)&serverAddress, sizeof(serverAddress));
  std::cout << "Socket listening" << std::endl;
  listen(serverSocket, 5);
}
DecisionSocketLinux::~DecisionSocketLinux() { close(serverSocket); }
void DecisionSocketLinux::SendAction(int action) const {
  char buffer[4] = {0};
  recv(clientSocket, buffer, sizeof(buffer), 0);
  std::cout << "Message from client: " << buffer << std::endl;
  send(clientSocket,buffer,sizeof(buffer),0);
}
void DecisionSocketLinux::ConnectSocket() {
  std::cout << "Accepting connections" << std::endl;
  clientSocket = accept(serverSocket, nullptr, nullptr);
}

int main() {
  std::cout << "Decision Socket Started" << std::endl;
  DecisionSocketLinux sock;
  sock.ConnectSocket();
  while (true) {
    sock.SendAction(3);
  }
  return 0;
}