#ifndef DECISION_SOCKET // include guard
#define DECISION_SOCKET

#define DEFAULT_PORT "3000"
#define DEFAULT_BUFLEN 512

#pragma comment(lib, "ws2_32")

#include <winsock2.h>
#include <windows.h>
#include <ws2tcpip.h>
#include <iphlpapi.h>
#include <stdio.h>
#include <string>

using namespace std;

class DecisionSocket {
    public:
        DecisionSocket();
        void SendAction(int action) const;
        void ConnectSocket();

    private:
        SOCKET ListenSocket_ = INVALID_SOCKET;
        SOCKET ClientSocket_ = INVALID_SOCKET;
};

#endif