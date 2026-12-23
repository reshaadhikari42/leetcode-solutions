class Solution:
    '''
    seems like we want the to use heap since we want the smallest processing time
    so my idea is to sort the tasks first by default which sorts it by first element
    now the fist element is the value that is first t i.e. tasks[0][0] that will run the tasks
    if [[1,3],[1,2]......] idk if sort will sort by second element if first is same or not
    but anyhow we insert all the tasks[i][0] == t into heap
    we insert it as heapq.heappush(heap, (tasks[i][1], i))
    we pop it and save i. and set time = tasks[i][0] + tasks[i][1]
    now t= time. and now we loop again from the previous index that we already looped up to and we loop from there till tasks[i][0] <= t
    and insert them to heap and then start popping
    we do this till the end of tasks is inserted. and all heap is popped to save in res array

    for this tho we cannot use i as it is already sorted but we need original index
    so we change the tasks and save the original indx in it and also add it to the heap

    time would be sorting tasks O(nlogn). heappush and heappop would also be O(nlogn) worst case..
    i feel like we can use deque somehow but can't figure out...
    '''
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        for i in range(len(tasks)):
            tasks[i].append(i)

        tasks.sort() #sorts by first element which is available time
        heap = []
        t = tasks[0][0] #we start at available time, bc before this nothig is available

        res = []
        i = 0
        while heap or i < len(tasks):
            while  i < len(tasks) and tasks[i][0] <= t:
                heapq.heappush(heap, (tasks[i][1], tasks[i][2])) #processing_time, indx
                i += 1

            #by here we add everything needed already
            if heap: #only runs when we added all tasks belw t < tasks[i][0]
                #we only pop one at a time
                processing_time , index = heapq.heappop(heap)
                t += processing_time
                res.append(index)
            else: #heap empty means nothing is ready to run so we need to add new task
                t = tasks[i][0] #we set t to next available time instead of incrementing by 1.
        return res