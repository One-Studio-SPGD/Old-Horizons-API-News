from flask import Flask, request

app = Flask("OldHorizons")



@app.route("/")
def main():
	return "Old Horizons 1.1!"
	
app.run()