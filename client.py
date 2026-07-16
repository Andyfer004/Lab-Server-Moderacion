import argparse

import requests


def main():
    parser = argparse.ArgumentParser(description="Cliente de moderacion de contenido")
    parser.add_argument("--host", required=True, help="IP del servidor provider")
    parser.add_argument("--port", required=True, help="Puerto del servidor provider")
    parser.add_argument("--text", required=True, help="Texto a moderar")
    args = parser.parse_args()

    url = f"http://{args.host}:{args.port}/moderate"

    try:
        response = requests.post(
            url,
            json={"text": args.text},
            headers={"Content-Type": "application/json"},
            timeout=5,
        )
        data = response.json()

        if response.status_code == 200:
            print(
                f"Verdict: {data['verdict'].upper()} | "
                f"Confidence: {data['confidence']} | "
                f"Reason: {data['reason']}"
            )
        elif response.status_code == 400:
            print(f"Error: {data.get('error', 'bad request')}")
        elif response.status_code == 500:
            print(f"Error del servidor: {data.get('error', 'internal server error')}")
        else:
            print(f"Error inesperado: HTTP {response.status_code}")

    except requests.exceptions.Timeout:
        print("Provider no disponible (timeout)")
    except requests.exceptions.ConnectionError:
        print("Provider no disponible")
    except ValueError:
        print("Error: respuesta del servidor no es JSON")


if __name__ == "__main__":
    main()
