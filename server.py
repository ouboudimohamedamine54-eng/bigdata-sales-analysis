#!/usr/bin/env python3
import json
import subprocess
from http.server import HTTPServer, SimpleHTTPRequestHandler

BASE = "/user/hadoop/sales/output"

def read_hdfs(folder):
    path = BASE + "/" + folder + "/part-00000"
    result = subprocess.check_output(
        ["hdfs", "dfs", "-cat", path],
        universal_newlines=True
    )
    return result.strip().splitlines()

class DashboardHandler(SimpleHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/api/data":
            try:
                products = []
                for line in read_hdfs("resultat"):
                    fields = line.split()
                    products.append({
                        "name": fields[0],
                        "quantity": int(fields[1]),
                        "revenue": float(fields[2])
                    })

                categories = []
                for line in read_hdfs("resultat_categorie"):
                    fields = line.split()
                    categories.append({
                        "name": fields[0],
                        "revenue": float(fields[1])
                    })

                dates = []
                for line in read_hdfs("resultat_date"):
                    fields = line.split()
                    dates.append({
                        "date": fields[0],
                        "revenue": float(fields[1])
                    })

                quantities = []
                for line in read_hdfs("resultat_quantite"):
                    fields = line.split()
                    quantities.append({
                        "name": fields[0],
                        "quantity": int(fields[1])
                    })

                top = []
                for line in read_hdfs("resultat_top"):
                    fields = line.split()
                    top.append({
                        "name": fields[0],
                        "quantity": int(fields[1])
                    })

                total_revenue = sum(p["revenue"] for p in products)
                total_quantity = sum(p["quantity"] for p in products)

                data = {
                    "total_revenue": total_revenue,
                    "total_sales": 15,
                    "total_quantity": total_quantity,
                    "top_product": max(top, key=lambda p: p["quantity"]),
                    "products": products,
                    "categories": categories,
                    "dates": dates,
                    "quantities": quantities,
                    "top": top
                }

                response = json.dumps(data).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(response)))
                self.end_headers()
                self.wfile.write(response)

            except Exception as error:
                self.send_error(500, str(error))
        else:
            super().do_GET()

server = HTTPServer(("0.0.0.0", 10002), DashboardHandler)
print("Serveur Big Data demarre sur le port 10002...")
server.serve_forever()
