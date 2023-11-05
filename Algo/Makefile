# the compiler: gcc for C program, define as g++ for C++
  CCX = gcc
 
  # compiler flags:
  #  -g     - this flag adds debugging information to the executable file
  #  -Wall  - this flag is used to turn on most compiler warnings
  CFLAGS  = -g -Wall

  main: main.o PacmanState.o Ghost.o SSS.o
        $(CCX) $(CFLAGS) -o main main.o PacmanState.o Ghost.o SSS.o


  main.o: main.cpp Ghost.h PacmanState.h SSS.h
        $(CCX) $(CFLAGS) -c main.cpp

 Ghost.o: Ghost.h
 PacmanState.o: PacmanState.h
 SSS.o: SSS.h             