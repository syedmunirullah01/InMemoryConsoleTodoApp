# """Entry point for the todo application."""

# import sys
# import os

# # Add the project root to the Python path
# sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# from src.services import TodoService
# from src.cli import CLI


# def main():
#     """Main function to run the todo application."""
#     service = TodoService()
#     cli = CLI(service)

#     try:
#         cli.run()
#     except KeyboardInterrupt:
#         print("\nGoodbye!")


# if __name__ == "__main__":
#     main()