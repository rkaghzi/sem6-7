# Helper functions for coordinate translation and validation

def algebraic_to_index(pos):
    # e.g., "e2" -> (6, 4)
    file = 'abcdefgh'
    rank = '87654321'
    if len(pos) != 2 or pos[0] not in file or pos[1] not in rank:
        return None
    return (rank.index(pos[1]), file.index(pos[0]))

def index_to_algebraic(index):
    file = 'abcdefgh'
    rank = '87654321'
    return file[index[1]] + rank[index[0]]
