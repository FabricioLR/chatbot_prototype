from faker import Faker

fake = Faker()

# Create a list of 100 sentences, each with exactly 50 words
sentences = [
    fake.sentence(nb_words=50, variable_nb_words=True) + "\n" 
    for _ in range(100)
]

with open("n8n_files/base_de_conhecimento.txt", "w") as file:
    file.writelines(sentences)