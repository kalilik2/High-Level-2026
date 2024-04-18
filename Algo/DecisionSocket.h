#ifndef DECISION_SOCKET // include guard
#define DECISION_SOCKET

#define DEFAULT_PORT "3000"
#define DEFAULT_BUFLEN 512

#include <winsock2.h>
#include <windows.h>
#include <ws2tcpip.h>
#include <iphlpapi.h>
#include <stdio.h>
#include <string>
#include <vector>

#include <ostream>
//#include "cpp-algo/Ghost.h"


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

struct State {
    char pacmanDir;
    char gameState;
    std::pair<int,int> pacbotPos;
    std::pair<int,int> cherryPos;
    //std::vector<Ghost> ghosts;
};

std::ostream& operator<<(std::ostream& os, State const& arg) {
    os << arg.pacmanDir << "," << arg.gameState << ",(" << arg.pacbotPos.first << "," << arg.pacbotPos.second << "),";
    os << "(" << arg.cherryPos.first << "," << arg.cherryPos.second << ")";
    os << std::endl;
    return os;
}

#endif