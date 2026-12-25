# For upstream

What could go back to
[antoniovazquezaraujo/beyond-space-trader](https://github.com/antoniovazquezaraujo/beyond-space-trader).
Nothing has been sent; David decides.

1. The packaged runtime lacks `jdk.unsupported`, so Lanterna cannot use
   `sun.misc.Signal` and the game never hears about a new window size (seen on
   Linux; run from a full JDK it works). One word in
   `BeyondSpaceTraderJava/pom.xml`.
2. The log goes to stderr, on top of the game's screen.
3. A terminal on Windows: `LauncherTerminal.java` and the C launcher.
