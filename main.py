from agent import BrowserAgent


def main():
    user_task = input("Enter task: ")
    agent = BrowserAgent()
    agent.run(user_task)


if __name__ == "__main__":
    main()
