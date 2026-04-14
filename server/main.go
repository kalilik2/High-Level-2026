package main

import (
	"C"
	"fmt"
	"log"
	"pacbot_server/game"
	"time"
)
import "unsafe"

import (
	"net/http"
    "github.com/gorilla/websocket"
)

var upgrader = websocket.Upgrader{
		CheckOrigin: func(r *http.Request) bool { return true },
}

func handler(w http.ResponseWriter, r *http.Request) {
    conn, err := upgrader.Upgrade(w, r, nil)
    if err != nil {
        log.Println("Upgrade error:", err)
        return
    }
    defer conn.Close()

    fmt.Println("Python Bot Connected!")
    Reset()

    // Wait and Force an update to fill the buffer
    time.Sleep(500 * time.Millisecond)
    Update() 

    // Loop until we get a valid first state
    var firstState string
    for i := 0; i < 10; i++ {
        firstState = C.GoString(Obs())
        if len(firstState) >= 152 {
            break
        }
        time.Sleep(100 * time.Millisecond)
        Update()
    }

    conn.WriteMessage(websocket.TextMessage, []byte(firstState))
    fmt.Printf("First state sent (%d bytes)\n", len(firstState))

    moveChan := make(chan []byte)
    go func() {
        for {
            _, message, err := conn.ReadMessage()
            if err != nil {
                return
            }
            moveChan <- message
        }
    }()

    ticker := time.NewTicker(100 * time.Millisecond) 
    defer ticker.Stop()

    for range ticker.C {
        select {
        case move := <-moveChan:
            if ge != nil {
                ge.StepGame(move)
            }
        default:
        }

        Update()

        cState := Obs()
        state := C.GoString(cState)
        
        // ONLY send if we actually have the full state
        if len(state) >= 152 {
            err = conn.WriteMessage(websocket.TextMessage, []byte(state))
            if err != nil {
                break
            }
        } else {
            // Debug: See why it's failing
            fmt.Printf("State too small: %d bytes\n", len(state))
        }
    }
}

var ge *game.GameEngine

//export Reset
func Reset() {
	if ge != nil {
		ge.Quit()
	}

	// Disable logging timestamps
	log.SetFlags(0)

	// Get the configuration info (config.go)
	conf := GetConfig()

	// Game engine setup (package game)
	game.ConfigNumActiveGhosts(min(conf.NumActiveGhosts, 4))
	ge = game.NewGameEngine(conf.GameFPS)
	ge.InitGame() // Run the game engine loop asynchronously

	// Set the enable for game command logging to be false by default
	game.SetCommandLogEnable(false)

	// Keep the game engine alive until a user types 'q'
	fmt.Println("Ready")
}

//export Step
func Step(msg *C.char, size C.int) {
	message := C.GoBytes(unsafe.Pointer(msg), size)
	ge.StepGame(message)
}

//export Update
func Update() {
	ge.Update()
}

//export Obs
func Obs() *C.char {
	return C.CString(string(ge.Obs()))
}

func main() {
	http.HandleFunc("/", handler)
	fmt.Println("Server starting on :3002...")
	log.Fatal(http.ListenAndServe(":3002", nil))
}
