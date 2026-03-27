import sys

def calculate_costs(x,y,costs,rows,columns,table):
    (cost1,cost2,cost3) = (costs[0],costs[1],costs[2])

    forcost3 = [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]
    forcost2 = [(x-1,y-1),(x-1,y+1),(x+1,y+1),(x+1,y-1)]

    for ix,iy in forcost3:
        if ix>=0 and ix<rows and iy>=0 and iy<columns and table[ix][iy]==0:
            return cost3

    for ix,iy in forcost2:
        if ix>=0 and ix<rows and iy>=0 and iy<columns and table[ix][iy]==0:
            return cost2
    return cost1

def route_finder(x,y,rows,columns,costs,visited,candidate_route,min_route,min_cost,table):
    total_cost = 0
    for rx, ry in candidate_route:
        total_cost += calculate_costs(rx,ry,costs,rows,columns,table)

    if total_cost > min_cost[0]: # for avoiding bigger cost and gain time
        return

    if y == columns - 1: #for checking until the end of column
        total_cost = 0
        for rx, ry in candidate_route:
            total_cost += calculate_costs(rx,ry,costs,rows,columns,table)

        if total_cost < min_cost[0]:
            min_cost[0] = total_cost
            min_route[:]= candidate_route[:] #to update min route
        return
           # (right),(up),(down),(left)
    steps = [(x, y+1),(x-1,y),(x+1,y),(x,y-1)]
    for ix, iy in steps:                                                # to avoid circle, control the visited points
        if ix >= 0 and ix < rows and iy >= 0 and iy < columns and table[ix][iy] == 1 and not visited[ix][iy]:
            visited[ix][iy] = True # marking the point
            candidate_route.append((ix, iy))
            route_finder(ix,iy,rows,columns,costs,visited,candidate_route,min_route, min_cost, table)

            candidate_route.pop() #delete the marked ones when leaving the current route
            visited[ix][iy] = False

def result_cost_and_route(table, costs, rows, columns):
    min_cost = [float('inf')]
    min_route = []
    for i in range(rows):
        #to start the uppermost cell and if it is 0 continue with sequence below
        if table[i][0] == 1:
            visited = [[False] * columns for _ in range(rows)] #initially retrieves each value as unvisited
            visited[i][0] = True
            route_finder(i, 0, rows, columns, costs, visited, [(i, 0)],min_route, min_cost, table)

    if min_cost[0] == float('inf'):
        return "There is no possible route!", []
    else:
        return f"Cost of the route: {min_cost[0]}",min_route

def main():
    with open(sys.argv[1], "r") as f_in, open(sys.argv[2], "w") as f_out:
        lines = f_in.readlines()
        costs = list(map(int, lines[0].strip().split(" ")))
        lines.remove(lines[0])# the first line of the input is no longer needed after taking the cost values.
        table = []
        for line in lines:
            table.append(list(map(int, line.strip().split(" "))))
        rows = len(table)
        columns = len(table[0])

        final_cost,final_route = result_cost_and_route(table, costs, rows, columns)
        f_out.write(final_cost)
        if final_route:
            f_out.write("\n")
            final_table = [row[:] for row in table]
            for (i, j) in final_route:
                final_table[i][j] = 'X'
            for i, row in enumerate(final_table):
                f_out.write(" ".join(str(point) for point in row))
                if i < len(final_table) - 1:
                    f_out.write("\n")

if __name__ == '__main__':
    main()
