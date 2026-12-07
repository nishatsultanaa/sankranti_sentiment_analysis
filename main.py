import functools
import logging
import socketserver
import threading
import time
from http.server import SimpleHTTPRequestHandler
from pathlib import Path
from dotenv import load_dotenv
from dsashboard import build_html_dashboard
from pipeline import SankranthiSentimentPipeline

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)


def start_dashboard_server(directory: Path) -> tuple[socketserver.TCPServer, str]:
    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(directory))
    server = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, f"http://127.0.0.1:{port}/dashboard.html"


def main():
    load_dotenv()

    target_states = [
        "Andhra Pradesh",
        "Telangana",
        "Tamil Nadu",
        "Kerala",
        "Karnataka",
    ]

    try:
        pipeline = SankranthiSentimentPipeline(model_name="gemini-3.5-flash-lite")
        report = pipeline.run(target_states)

        json_output = report.model_dump_json(indent=2)
        print("\n=== FINAL CONSOLIDATED JSON REPORT ===\n")
        print(json_output)

        project_dir = Path(__file__).parent
        dashboard_file = project_dir / "dashboard.html"
        build_html_dashboard(json_output, dashboard_file)

        server, url = start_dashboard_server(project_dir)
        print(f"\nDashboard URL: {url}")
        print("Press Ctrl + C in PowerShell to stop the server.\n")

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nStopping dashboard server...")
        finally:
            server.shutdown()
            server.server_close()

    except Exception as e:
        logging.error(f"Pipeline execution aborted: {e}")


if __name__ == "__main__":
    main()
