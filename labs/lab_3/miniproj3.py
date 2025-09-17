def max_run(l: list) -> list:
    """Returns the longest 'run' in the list.
    Example:  max_run([ 1, 1, 2, 2, 2, 3, 3 ]
    returns [2, 2, 2]
    """
    if len(l) == 0:
        return 0
    if len(l) == 1:
        return 1
    cur_item = l[0]
    longest = 0
    cur_run = 1
    for item in range(1,len(l)):
        if l[item] == l[item-1]:
            cur_run += 1
        else:   
            if cur_run > longest:
                longest = cur_run
            cur_run = 1 
    if cur_run > longest: 
        longest = cur_run
    return longest


    # for item in l:
    #     if item == cur_item:
    #         cur_run.append(item)
    #     else:
    #         if len(cur_run) > len(longest):
    #             longest = cur_run
    #         if len(cur_run) == len(longest):
    #             cur_run  = [item]
    #             cur_item = l[item]
    #         cur_run = [item]
    #         cur_item = l[item]
    # return longest


#MINI PROJ 1
# def max_run(l: list) -> int: 
#     if len(l) == 0:
#         return 0
#     if len(l) == 1:
#         return 1
#     record = 0
#     run = 1
#     for i in range(1,len(l)):
#         if l[i] == l[i-1]:
#             run += 1
#         else:   
#             if run > record:
#                 record = run
#             run = 1 
#     if run > record: 
#         record = run
#     return record

print(max_run([ 1,  2, 3]))