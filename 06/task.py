import sys


def main():
    file = sys.argv[1]
    with open(file, 'r') as f:
        content = f.read().split()
    print(task1(content))
    # print(task2(content, 2026))


def task1(content) -> int:
    graph: dict[int, set[int]] = {}
    for line in content:
        update_graph(line, graph)
    corners = find_leq_2d_vertices(graph)
    while (len(graph) > 1):
        corners = remove_corners(graph, corners)

    return list(graph.keys())[0]



def remove_corners(g, corners) -> set[int]:
    '''removes corners from the grid g,
    and also creates a list of the new corners'''
    new_corners = set()
    for c in corners:
        c_neighs = g[c]
        for n in c_neighs:
            n_neighs = g[n]
            n_neighs.remove(c)
            if len(g[n]) <= 2:
                new_corners.add(n)
        g.pop(c)
    return new_corners


def update_graph(line, nodes) -> None:
    from_id, to_ids = parse_line(line)
    if nodes.get(from_id, None):
        nodes[from_id] |= to_ids
    else:
        nodes[from_id] = to_ids

    for node_id in to_ids:
        if nodes.get(node_id, None):
            nodes[node_id].add(from_id)
        else:
            nodes[node_id] = {from_id}
    return


def find_leq_2d_vertices(graph) -> set[int]:
    res = set()
    for k, v in graph.items():
        if len(v) <= 2:
            res.add(k)

    return res


def parse_line(line) -> tuple[int, set[int]]:
    split_line = line.split('-')
    from_id = split_line[0]
    to_ids = split_line[1].split(',')
    to_ids_set: set[int] = set(map(lambda x: int(x), to_ids))
    return int(from_id), to_ids_set


main()
