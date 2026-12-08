# Version 0.0.2

# WARNING!!

This program uses keylogger, a python script that records user inputs, this script is being used to record only specific key presses. So please do not mistake this as malware.

Also this can only be ran in a desktop environment, and not from a codespace (I tested it, it doesn't work)

## Final Product

I got a version of the program that is working, yay!!!

### Abstract

Attention Detection is a program that uses an algorithm to detect if a user is playing a game instead of working on an assignment. The program does this by getting the user's keyboard inputs and correlates those with the algorithm to see if the keyboard inputs imply that the user is playing a game.

### Goals

* Making it an application/exe that can open via the taskbar -- [Failed]
   * I really wanted to make it work, but because of how I had to keep trying alternate methods of making the program an executable and failing, I just gave up.

* Being able to read user keyboard inputs -- [Succeed]
   *  I implemented this because it was one of the main tells that someone is playing a game
   * Being able to detect mouse inputs -- [Failed]
      * I wanted to implement this because some games don't require key presses, but I didn't have enough time and being lazy

* Making it without mostly relying on AI -- [Failed]
   * I was able to learn alot from trying to make it in Java (ex: JPanel), but as soon as it came to implement the keylogger, I had to revert the program into a python script, a coding language I am only familiar with making graphs in. It is possible to implement keylogger in Java, but I was not trusting the AI to make that. So with the advice that it was easier with Python, I had the AI convert what I had into python and looked up a tutorial.

* Having an adjustable timer -- [Succeed]
   * I implemented this because locking it to 30 minutes may be innefficent

* Implementing Notifications -- [Succeed]
   * I implemented this because it gets the users attention
      * I originally thought this was broken but upon reloading vscode, but it worked so Im just going with it now

* Being able to open URLS -- [Succeed]
   * I implemented URLS because I thought it would be an efficent way to guide the user into actually doing their work.

### Other

#### Characteristics

* Helps with productivity
* Uses an otherwise malicious script for an innocent purpose

#### Things that would be nice to add

* Mouse input detection


