package game

import (
	"log"
	"sync"
	"time"
)

// Keep track of number of active game engines (should only be one)
var activeGameEngines = 0

// Mutex to protect numActiveGameEngines
var muAGE sync.Mutex

/*
A game engine object, to act as an intermediary between the web broker
and the internal game state - its responsibility is to read responses from
clients and routinely send serialized copies of the game state to them
*/
type GameEngine struct {
	quitCh     chan struct{}
	state      *gameState
	ticker     *time.Ticker // serves as the game clock
	outputBuf  []byte
	serLen     int
	justTicked bool
}

// Create a new game engine, casting channels to be uni-directional
func NewGameEngine(clockRate int32) *GameEngine {

	// Time between ticks
	_tickTime := 1000000 * time.Microsecond / time.Duration(clockRate)
	ge := GameEngine{
		quitCh: make(chan struct{}),
		state:  newGameState(),
		ticker: time.NewTicker(_tickTime),
	}

	// Return the game engine
	return &ge
}

// Quit by closing the game engine, in case the loop ends
func (ge *GameEngine) Quit() {

	// Log that the game engine successfully quit
	log.Println("\033[35mLOG:  Game engine successfully quit\033[0m")

	// Free up the ticker
	ge.ticker.Stop()
}

// Start the game engine - should be launched as a go-routine
func (ge *GameEngine) InitGame() {

	// Output buffer to store the serialized output
	ge.outputBuf = make([]byte, 256)

	// Length of the serialized output
	ge.serLen = 0

	// Flag to keep track of whether the last iteration of the loop was a tick
	ge.justTicked = true
}

func (ge *GameEngine) StepGame(msg []byte) []byte {
	/*
		If the game did not just tick, we know it was paused, so we can skip
		these steps as they were already done during the first paused tick
	*/
	if ge.justTicked && ge.state.updateReady() {
		/* STEP 1: Update the ghost positions if necessary */

		// Update all ghosts at once
		ge.state.updateAllGhosts()

		// Try to respawn Pacman (if it is at an empty location)
		ge.state.tryRespawnPacman()

		// If we should pause upon updating, do so
		if ge.state.getPauseOnUpdate() {
			ge.state.pause()
			ge.state.setPauseOnUpdate(false)
		}

		// Check for collisions
		ge.state.checkCollisions()

		/*
			Decrement all step counters, and decide if the mode, penalty,
			or fruit states should change
		*/
		ge.state.handleStepEvents()

		/* STEP 2: Start planning the next ghost moves if an update happened */

		// Plan the next ghost moves
		ge.state.planAllGhosts()
	}

	/* STEP 3: Serialize the current game state to the output buffer */

	// Re-serialize the current state
	ge.serLen = ge.state.serFull(ge.outputBuf, 0)

	/* STEP 4: Write the serialized game state to the output channel */

	// Check if a write will be blocked, and try to write the serialized state
	output := ge.outputBuf[:ge.serLen]

	/*
		If the write was blocked for too long (> 1ms), send a warning
		to the terminal
	*/

	/* STEP 5: Read the input channel and update the game state accordingly */

	rst := ge.state.interpretCommand(msg)
	if rst { // Reset if necessary
		ge.state = newGameState()
		ge.state.updateAllGhosts()
		ge.state.handleStepEvents()
		ge.state.planAllGhosts()
		ge.justTicked = true
	}
	/* STEP 6: Update the game state for the next tick */

	// Increment the number of ticks
	if !ge.state.isPaused() {
		ge.justTicked = true
		ge.state.nextTick()
	} else {
		ge.justTicked = false
	}

	return output
}
