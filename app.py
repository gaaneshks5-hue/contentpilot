def get_user_input():
    topic = input("Enter YouTube video topic: ")
    audience = input("Enter target audience: ")
    tone = input("Enter tone (example: friendly, energetic, professional): ")
    duration = input("Enter video duration (example: 8 minutes): ")

    return {
        "topic": topic,
        "audience": audience,
        "tone": tone,
        "duration": duration
    }
def create_title_ideas(topic, audience):
    titles = [
        f"{topic} for {audience}: Complete Beginner Guide",
        f"How to Get Started With {topic} in this era ",
        f"5 Mistakes {audience} Make With {topic}",
        f"{topic} Explained Simply for Beginners",
        f"The Best Way to Learn {topic} Fast"
    ]
    return titles
def create_description(topic, audience, duration):
    description = f"""In this {duration} video, you will learn the basics of {topic} in a simple and practical way.

This video is made for {audience} who want to understand {topic} without confusion.

You will learn:
- What {topic} means
- Why {topic} is important
- A step-by-step beginner approach
- Common mistakes to avoid
- Practical tips to improve faster

If you find this video helpful, like, share, and subscribe for more beginner-friendly content.

#{topic.replace(" ", "")} #{audience.replace(" ", "")} #BeginnerGuide
"""
    return description
def create_tags(topic):
    base_tags = [
        topic,
        f"{topic} tutorial",
        f"{topic} for beginners",
        f"learn {topic}",
        f"{topic} guide",
        f"{topic} tips",
        "beginner guide",
        "how to learn",
        "step by step tutorial"
    ]
    return ", ".join(base_tags)


def create_script(topic, audience, tone, duration):
    script = f"""[HOOK - 0:00 to 0:20]

If you are a {audience} and want to understand {topic}, this video is for you.

Most beginners feel confused because they do not know where to start.

In this video, I will explain {topic} in a simple, {tone} way so you can understand it step by step.

[INTRO - 0:20 to 0:45]

Welcome back to the channel.
Today, we are going to talk about {topic}.

By the end of this video, you will understand:
1. What {topic} means
2. Why it is important for {audience}
3. How to get started
4. Common mistakes to avoid

[SECTION 1 - What is {topic}?]

Let us start with the basics.

{topic} is important because it helps {audience} solve real problems and improve their skills.

For example, instead of trying to learn everything at once, you can start with one small part of {topic} and practice it daily.

[SECTION 2 - Why {topic} matters]

Many {audience} ignore {topic} because it looks difficult in the beginning.

But once you understand the basics, it becomes much easier.

Learning {topic} can help you:
- Save time
- Build confidence
- Avoid common mistakes
- Get better results
- Create new opportunities

[SECTION 3 - Step-by-step guide]

Here is a simple step-by-step method.

Step 1: Learn the basic concepts of {topic}.

Step 2: Practice with one small example.

Step 3: Repeat the process until it feels natural.

Step 4: Learn from mistakes and improve gradually.

Step 5: Apply what you learned in a real situation.

[SECTION 4 - Common mistakes]

Beginners often make these mistakes:

Mistake 1: Trying to learn everything in one day.

Mistake 2: Watching videos without practicing.

Mistake 3: Comparing themselves with experts.

Mistake 4: Giving up too early.

Avoid these mistakes and focus on consistent progress.

[CTA - Call To Action]

If you found this video helpful, press the like button.

Subscribe to the channel for more simple videos about {topic}.

Comment below and tell me which part you want me to explain next.

[OUTRO]

Thanks for watching.

Remember: start small, practice regularly, and improve every day.

See you in the next video.
"""
    return script


def save_to_file(content, filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)
    print(f"\nSaved successfully as: {filename}")


def main():
    print("Welcome to ContentPilot - YouTube Script Writer")
    print("----------------------------------------------")

    user_input = get_user_input()

    topic = user_input["topic"]
    audience = user_input["audience"]
    tone = user_input["tone"]
    duration = user_input["duration"]

    titles = create_title_ideas(topic, audience)
    description = create_description(topic, audience, duration)
    tags = create_tags(topic)
    script = create_script(topic, audience, tone, duration)

    final_output = "TITLE IDEAS:\n\n"

    for index, title in enumerate(titles, start=1):
        final_output += f"{index}. {title}\n"

    final_output += "\n\nYOUTUBE DESCRIPTION:\n\n"
    final_output += description

    final_output += "\n\nTAGS:\n\n"
    final_output += tags

    final_output += "\n\n"
    final_output += script

    print("\nGenerating your YouTube content...\n")
    print(final_output)

    filename = topic.replace(" ", "_").lower() + "_youtube_script.txt"
    save_to_file(final_output, filename)


if __name__ == "__main__":
    main()


