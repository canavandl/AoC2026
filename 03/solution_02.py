
def count_trees(tree_map_raw: list[str]):
    tree_map = [[cell == "#" for cell in row.rstrip("\n")] for row in tree_map_raw]
    origin = [0,0]
    num_trees = 0

    while True:
        p_0, p_1 = origin[0], origin[1] + 1
        # only search through cursor space if the origin is at a tree
        if tree_map[origin[0]][origin[1]]:
            for cursor_0 in range(p_0, len(tree_map)):
                for cursor_1 in range(p_1, len(tree_map[0])):
                    # correct for rotation
                    dimension_delta = ((cursor_0 - origin[0]) - (cursor_1 - origin[1]))
                    # a rotation requires an even number of steps (up and over essentially)
                    if dimension_delta % 2 == 1:
                        continue
                    # this rotates clockwise from the origin
                    a_point = [origin[0] + dimension_delta//2, cursor_1 + dimension_delta//2]
                    b_point = [cursor_0 - dimension_delta//2, origin[1] - dimension_delta//2]
                    # print(f"origin: {origin}, cursor: {cursor_0, cursor_1}, a_point: {a_point}, b_point: {b_point}")
                    if (
                        # check two computed corners exist in the map
                        (0 <= a_point[0] < len(tree_map)) 
                        and (0 <= a_point[1] < len(tree_map[0]))
                        and (0 <= b_point[0] < len(tree_map)) 
                        and (0 <= b_point[1] < len(tree_map[0])
                         # and that all corners contain a tree
                        and tree_map[origin[0]][origin[1]] 
                        and tree_map[a_point[0]][a_point[1]] 
                        and tree_map[b_point[0]][b_point[1]] 
                        and tree_map[cursor_0][cursor_1]
                        )):
                            # print(f"Tree: origin: {origin}, cursor: {cursor_0, cursor_1}, a_point: {a_point}, b_point: {b_point}")
                            num_trees += 1
        # we need to leave a cell to the right for the cursor
        if origin[1] < len(tree_map[0]) - 2:
             origin[1] += 1
        # we need to leave a cell below for the cursor
        elif origin[0] < len(tree_map) - 2:
            origin[0], origin[1] = origin[0] + 1, 0
        # exit condition: we've covered the entire search space
        else:
             break 
            
    return num_trees

if __name__ == "__main__":
    with open('./input.txt') as f:
        tree_map = f.readlines()
        num_trees = count_trees(tree_map)
        print(f"total trees: {num_trees}")

