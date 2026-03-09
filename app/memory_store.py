memory = {}

def store_context(user,message):

    if user not in memory:
        memory[user] = []

    memory[user].append(message)

def get_context(user):

    return memory.get(user,[])