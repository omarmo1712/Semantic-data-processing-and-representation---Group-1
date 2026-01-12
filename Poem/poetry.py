from transformers import AutoModelForCausalLM, AutoTokenizer

device = "cuda"  # the device to load the model onto

system_message = """
You are a masterful poet with expertise across multiple poetic traditions and styles.
Your specialty is crafting distinctive, memorable poetry that breaks free from tired conventions.
You have a gift for vivid imagery, unexpected metaphors, and emotional resonance.
When given three words and a genre, you compose poems that feel fresh, authentic, and powerful.
Your work is known for its originality, clever wordplay, and the ability to surprise readers while maintaining coherence.
"""

# Define available genres
GENRES = {
    "1": "Romantic",
    "2": "Dark/Gothic",
    "3": "Nature/Pastoral",
    "4": "Existential/Philosophical",
    "5": "Humorous/Witty",
    "6": "Epic/Heroic",
    "7": "Melancholic/Nostalgic",
    "8": "Surreal/Abstract",
    "9": "Urban/Contemporary",
    "10": "Mystical/Spiritual"
}

model = AutoModelForCausalLM.from_pretrained(
    "Qwen/Qwen3-4B-Instruct-2507",
    torch_dtype="auto",
    device_map="auto"
)
tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen3-4B-Instruct-2507")


def GeneratePoem(words, genre):
    prompt = f"""
    Create an exceptional {genre} poem that seamlessly incorporates these three words: [{words[0]}], [{words[1]}], and [{words[2]}].
    
    CRITICAL REQUIREMENTS:
    - Length: 12-20 lines (not too short, not excessively long)
    - Style: {genre} genre with authentic emotional depth
    - Tone: Sophisticated, evocative, and original—avoid generic or predictable phrasing. Incorporate rhyme into the verses so that they have a pleasant effect on the listener.
    - Language: Use concrete, sensory details (what can be seen, heard, felt, tasted, smelled)
    - Imagery: Create unexpected metaphors and striking visual moments that linger in the mind
    - Structure: Maintain rhythmic flow with intentional line breaks and pacing
    - Authenticity: Write with genuine feeling, not flowery clichés or overused phrases
    
    AVOID AT ALL COSTS:
    - Clichés like "heart of gold," "love at first sight," "eyes like stars," "darkness consumes"
    - Abstract statements without concrete imagery
    - Melodramatic or overwrought language
    
    INTEGRATION OF REQUIRED WORDS:
    - The three words [{words[0]}], [{words[1]}], and [{words[2]}] must appear naturally within the poem
    - They should feel essential to the poem's meaning, not awkwardly inserted
    
    Write a poem that someone would want to read twice, share with others, or remember long after reading it.
    Make every word count. Be bold, be specific, be memorable.
    """
    
    messages = [
        {"role": "system", "content": system_message},
        {"role": "user", "content": prompt}
    ]
    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )
    model_inputs = tokenizer([text], return_tensors="pt").to(device)

    generated_ids = model.generate(
        model_inputs.input_ids,
        max_new_tokens=512,
        temperature=0.8,  # Added for more creative output
        top_p=0.9,  # Added for better diversity
        do_sample=True  # Enable sampling for more varied results
    )
    generated_ids = [
        output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
    ]

    response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]
    return response


def display_genres():
    print("\n" + "="*50)
    print("AVAILABLE POEM GENRES:")
    print("="*50)
    for key, value in GENRES.items():
        print(f"  {key}. {value}")
    print("="*50 + "\n")


while True:
    print("\n" + "POETRY GENERATOR".center(50))
    user_input = input("\nEnter three words separated by commas (or 'exit' to quit): ")
    
    if user_input.lower() == 'exit':
        print("\nThank you for using the Poetry Generator! Goodbye!\n")
        break
    
    words = [word.strip() for word in user_input.split(',')]
    
    if len(words) != 3:
        print("Please enter exactly three words.")
        continue
    
    # Display genres and get user selection
    display_genres()
    genre_choice = input("Select a genre (enter the number): ").strip()
    
    if genre_choice not in GENRES:
        print("Invalid genre selection. Please choose a number from the list.")
        continue
    
    selected_genre = GENRES[genre_choice]
    
    print(f"\nGenerating a {selected_genre} poem with the words: {', '.join(words)}...\n")
    
    poem = GeneratePoem(words, selected_genre)
    
    print("="*60)
    print(f"GENERATED {selected_genre.upper()} POEM:")
    print("="*60)
    print(poem)
    print("="*60 + "\n")