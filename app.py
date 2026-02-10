from flask import Flask, render_template
from simulator import NetworkSimulator

app = Flask(__name__)
sim = NetworkSimulator("devices.yaml")

@app.route("/")
def home():
    results = sim.health_check()
    config = sim.generate_config()
    sim.save_logs()

    return render_template("index.html",
                           results=results,
                           config=config)


if __name__ == "__main__":
    app.run(debug=True)
