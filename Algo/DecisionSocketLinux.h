#ifndef DECISION_SOCKET_LINUX
#define DECISION_SOCKET_LINUX

class DecisionSocketLinux {
    public:
        DecisionSocketLinux();
        ~DecisionSocketLinux();
        void SendAction(int action) const;
        void ConnectSocket();

    private:
        int kPort = 3000;
        int serverSocket = -1;
        int clientSocket = -1;
};

#endif