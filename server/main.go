package main

import (
	"C"
	"fmt"
	"log"
	"pacbot_server/game"
)
import "unsafe"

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

}
