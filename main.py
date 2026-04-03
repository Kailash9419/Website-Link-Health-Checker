import argparse
from link_checker import check_links

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Website Link Health Checker")
    parser.add_argument("url", help="Enter website URL")

    args = parser.parse_args()

    check_links(args.url)