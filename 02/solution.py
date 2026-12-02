from collections import Counter

INSTRUCTIONS = "byvryoororyvbvrryrroyoovrrvvorroybryrvorbobyooyyrorvyvvovoboroyoyoyovobovorvyrorbovryvvoryrvyoorvroooyyvyyyrvobbovoyorrroobryovoborvrvyrororbvoryrvyyrrrbborovryvovbyoyryoyyyrobbovrbbyrrvovrooorvoooorovboorbrvbroorvyrbbyoyyyrrbvyyyryvyrovrbrbryrobbvbroovovvyoyyryyvbryvybororooryooyorrrorvyovooyyyryvobrrvyrvvoovoyvobobyvvybryrooryorbvryborbvbooorrrbyobovrroyoovroborrvbyyybbrobbrrvroovvoovororrbbbyoyyobobyryrbryryorvbvorvrvoybrryoorrryrvoooyyoyvrobroyoyvbyyryoryvobyobbyobvvybrrbrvvvorvyrrbyvoorbyyoroorvbyovooorrryborryboorbybybyrbobrorroyrryooyooyborrbbobooroyboroybvrorororrvrrrbooooyobryyvvoroovyboyrrbyyoyvyooborovrrvboobovryovovbrvororoobobbryorrybboborryyoryryrvrryoyobryrybbrobryryrrovyyryvvoorboroyrroyboovovorryrybboybooyboobboyrrrrooyrorvyrrvyrvvoooovrvrrbrobbryoyrrrvvorryorrrrvorbyyoobrrvrboobvoyoyrbooryrbvbrobvoyyyovyoorvvvyovroobryorvbborvyoyrryyorrvoboyooyobvbryorryrvbyororryrvyyobvrroroorroovryryvbyvroyyyvoyoyryoryoyrbrvryyvboyyorvrrovorryovbryoobboyryrrbvrbybbbooobbvobbrvyyovry"

# a generator could build this more cleanly
WAYPOINTS = "roygbv" * 100000

def find_distance_traveled():
    # the rules say we don't inspect our current location so we need to start at one
    distance_traveled = 1 
    for _, instruction in enumerate(INSTRUCTIONS):
        distance_traveled = WAYPOINTS.find(instruction, distance_traveled + 1)
    return distance_traveled  

def find_max_travel_distance():
    current_location = 0
    instruction_counter = Counter(INSTRUCTIONS)
    while instruction_counter.total() > 0:
        # a better solution would be to step forward over the waypoints and drop potential moves. oh well
        possible_moves = {instr: WAYPOINTS.find(instr, current_location + 1) 
                          for instr, count in instruction_counter.items() if count > 0}
        best_move = max(possible_moves.items(), key=lambda x: x[1])
        instruction_counter.subtract(best_move[0])
        current_location = best_move[1]
    return current_location


if __name__ == "__main__":
    distance_traveled = find_distance_traveled()
    print(f"Distance Traveled: {distance_traveled}")

    max_travel_distance = find_max_travel_distance()
    print(f"Maximum Travel Distance: {max_travel_distance}")