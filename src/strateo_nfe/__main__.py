import argparse
import json

from .catalog import Environment, Model, UF_CODES, route


def main():
    parser = argparse.ArgumentParser(description="Look up a regular SEFAZ authorizer.")
    parser.add_argument("uf", choices=sorted(UF_CODES))
    parser.add_argument("model", type=int, choices=[int(model) for model in Model])
    parser.add_argument("environment", type=int, choices=[1, 2])
    args = parser.parse_args()
    result = route(args.uf, Model(args.model), Environment(args.environment))
    print(json.dumps({
        "uf": result.uf, "model": result.model, "environment": result.environment,
        "authority": result.authority, "endpoints": dict(result.endpoints),
        "source": result.source,
    }, indent=2))


if __name__ == "__main__":
    main()
