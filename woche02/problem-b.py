import sys


def build_graph(
    relations: list[tuple[int, int]],
    marriages: list[tuple[int, int]],
):

    graph = {}
    for a, b in relations + marriages:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)

    return graph


def get_all_connections(fugger: int, graph: dict) -> list[int]:
    visited = set()
    stack = [fugger]

    while stack:
        person = stack.pop()

        if person in visited:
            continue

        visited.add(person)

        for neighbor in graph.get(person, []):
            if neighbor not in visited:
                stack.append(neighbor)

    visited.remove(fugger)  # Fugger himself is not his own relative
    return list(visited)


def get_all_married(marriages: list[tuple[int, int]]) -> list[int]:

    married_persons = []

    for marriage in marriages:
        married_persons.extend(marriage)

    return married_persons


def main():
    data = sys.stdin.readlines()
    info = [int(num) for num in data[0].strip().split()]

    num_people = info[0]
    num_relations = info[1]
    num_marriages = info[2]

    balances = [int(num) for num in data[1].strip().split()]

    relations = []
    for i in range(2, 2 + num_relations):
        relations.append(tuple(map(int, data[i].strip().split())))

    marriages = []
    for i in range(num_relations + 2, num_relations + 2 + num_marriages):
        marriages.append(tuple(map(int, data[i].strip().split())))

    # print(f"num_people: {num_people}")
    # print(f"num balances = {len(balances)}")
    # print(f"balances: {balances}")

    # print(f"relations: {relations}")
    # print(f"marriages: {marriages}")

    # remove persons that are married
    married_persons = get_all_married(marriages)

    # relations = [t for t in relations if not any(x in set(married_persons) for x in t)]
    # print(f"new relations: {relations}")

    fugger = num_people

    graph = build_graph(marriages, relations)

    connected_persons = get_all_connections(num_people, graph)
    excluded_persons = set(married_persons) | set(connected_persons) | {fugger}

    # print(f"married_persons: {married_persons}")
    # print(f"connected_persons: {connected_persons}")
    # print(f"excluded_persons: {excluded_persons}")

    filtered_balances = [
        x for i, x in enumerate(balances, start=1) if i not in excluded_persons
    ]
    # print(f"filtered_balances: {filtered_balances}")

    if filtered_balances:
        print(max(filtered_balances))
    else:
        print("impossible")


if __name__ == "__main__":
    main()
