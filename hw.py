from groq import generate_response
def reinforcement_learning_activity():
    print("\n=== reinforcement learning activity ===")
    prompt = input("enter a prompt for the ai model:").strip()
    if not prompt:
        print("please enter a prompt to run the activity")
        return
    initial_response = generate_response(prompt,temperature=0.3,max_tokens=1024)
    print(f"\ninitial ai response:{initial_response}")
    try:
        rating = int(input("rate the response from 1 (bad) to 5(good):").strip())
        if rating < 1 or rating >5:
            print("invalid rating using 3")
            rating = 3
    except ValueError:
        print("invalid rating using 3")
        rating = 3
    feedback = input("provide feedback for improvement:").strip()
    improved_response = f"{initial_response} (improved with your feedback:{feedback})"
    print(f"\nimproved ai response:{improved_response}")
    print("\nreflection:")
    print("1.how did the model's response improve with feedback?")
    print("2. How does reinforcement learning help AI to improve its performance over time?")
def role_based_prompt_activity():
    print("\n === role-based prompts activity ===\n")
    category = input("enter a category:").strip()
    item = input(f"enter a specific {category} topic:").strip()
    if not category or not item:
        print("please fill in both feilds to run the activity")
        return
    teacher_prompt = f"You are a teacher. Explain {item} in simple terms."
    expert_prompt = f"You are an expert in {category}. Explain {item} in a detailed, technical manner."
    business_prompt = f"As a business leader, explain how {item} can impact your industry."
    peer_prompt = f"Explain {item} in terms a college student would understand."
    teacher_response = generate_response(teacher_prompt, temperature=0.3, max_tokens=1024)
    expert_response = generate_response(expert_prompt, temperature=0.3, max_tokens=1024)
    business_response = generate_response(business_prompt, temperature=0.3, max_tokens=1024)
    peer_response = generate_response(peer_prompt, temperature=0.3, max_tokens=1024)
    print(f"\n--- Teacher's Perspective ---\n{teacher_response}")
    print(f"\n--- Expert's Perspective ---\n{expert_response}")
    print(f"\n--- Business Leader's Perspective ---\n{business_response}")
    print(f"\n--- Peer Student's Perspective ---\n{peer_response}")
    print("\nReflection:")
    print("1. How did the AI's response differ between different roles?")
    print("2. How can role-based prompts help tailor AI responses for different contexts?")
def run_activity():
        print("\n === ai learning activity ===")
        choice = input("which activity would you like to run(1: Reinforcement Learning, 2: Role-Based Prompts): ").strip()
        if choice == "1":
                reinforcement_learning_activity()
        elif choice == "2":
                role_based_prompt_activity()
        else:
                print("Invalid choice. Please choose either 1 or 2.")
        
if __name__ == "__main__":
    run_activity()
        