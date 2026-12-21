import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/package")
def package_lookup():
    name = request.args.get("name", "")
    conn = sqlite3.connect("packages.db")
    query = "SELECT * FROM packages WHERE name = '" + name + "'"
    return str(conn.execute(query).fetchall())


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    return subprocess.check_output("ping -c 1 " + host, shell=True)
