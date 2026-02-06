# ------------------------------------------------------------
# Greedy scheduling: "Shortest Processing Time (SPT) among AVAILABLE tasks"
# ------------------------------------------------------------
# 1) First check for cycle using DFS (if cycle => impossible).
# 2) If no cycle:
#    Repeat until all tasks are scheduled:
#      - available = tasks whose ALL prerequisites are already scheduled
#      - sort available by (processing_time, task_id/name) using INSERTION SORT
#      - pick the first one and append to the output order
#
# This guarantees:
#   - Constraints are always satisfied
#   - Among currently-available tasks, the smaller-time task is chosen first
# ------------------------------------------------------------
from has_cycle import has_cycle
class CycleError(Exception):
    pass


def add_task(prereqs, times, task, must_run_before, time=0):
    """
    prereqs[task] = list of tasks that must execute before `task`
    times[task]   = processing time for `task`
    """
    # YOUR CODE HERE

    # Ensure prerequisite tasks exist 
    for p in must_run_before:
        if p not in prereqs:
            prereqs[p] = []
        if p not in times:
            times[p] = 0


def insertion_sort_by_tuples(available,key_tuples):
    """
    Sort `available` IN-PLACE using the provided `key_tuples`.

    Parameters
    ----------
    available:
        List of items to sort (e.g., task names).
    key_tuples:
        A list of tuples aligned with `available` by index, where
        key_tuples[i] is the sort-key for available[i].
        Example key: (times.get(x, 0), x)

    Behavior
    --------
    - Sorts by key_tuples ascending (Python tuple lexicographic order).
    - Keeps `available` and `key_tuples` synced while sorting.
    - Returns the sorted `available` (same object, now reordered).
    """
    # YOUR CODE HERE

    return available


# --- Example usage ---
# available = ["C", "A", "B"]
# times = {"A": 2, "B": 2, "C": 1}
# key_tuples = [(times.get(x, 0), x) for x in available]
# insertion_sort_by_tuples(available, key_tuples)
# print(available)  # -> ['C', 'A', 'B']



def get_available_tasks(prereqs, scheduled_set):
    """
    Returns tasks whose prerequisites are all in scheduled_set.
    """
    # YOUR CODE HERE

    return available


def schedule_tasks_spt(prereqs, times):
    """
    Shortest Processing Time (SPT) among currently available tasks.
    Assumes you already checked: has_cycle(prereqs) == False

    Returns:
      order       : list of tasks
      finish_times: list of cumulative finish times on a single machine
    """
        # ==================================================
    # TODO 1: Ensure all referenced tasks exist
    # ==================================================
    #
    # Rules:
    #   - If a task appears in prereqs but not in times, set its time to 0.
    #   - If a prerequisite task appears but is missing from prereqs, add it with
    #     an empty prerequisite list, and ensure it exists in times (time 0 if needed).
    #
    # Hint:
    #   - Loop over each task in prereqs and then over its prerequisite list.
    #   - You may need to create missing keys in prereqs/times.
    # YOUR CODE HERE


    # ==================================================
    # TODO 2: Initialize scheduling state
    # ==================================================
    # Create:
    #   - order: list of final schedule
    #   - scheduled_set: Fixed size Array. length must not exceed 26.
    #   - current_time: integer starting at 0 (cumulative time)
    #   - finish_times: empty list (completion time after each scheduled task)
    # YOUR CODE HERE
    
    # ==================================================
    # TODO 3: Repeat until all tasks are scheduled
    # ==================================================
    # Condition:
    #   - Continue until len(order) == len(prereqs)
    #
    # Each iteration:
    #   1) Compute available tasks using get_available_tasks(prereqs, scheduled_set)
    #   2) If available is empty: raise an error (cycle check is done elsewhere)
    #   3) Build tuple keys for sorting using (time, task_name)
    #   4) Call insertion sort here: insertion_sort_by_tuples(available, task_time_tuple)
    #   5) Pick the first task (SPT + tie by name)
    #   6) Update order, scheduled_set, current_time, finish_times
    while len(order) < len(prereqs):

        # ==============================================
        # TODO 3.1: Compute currently available tasks
        # ==============================================
        available = get_available_tasks(prereqs, scheduled_set)
        # YOUR CODE HERE (if you need extra processing)

        # ==============================================
        # TODO 3.2: Handle empty available list
        # ==============================================
        # Note:
        #   - This should not happen if cycle detection is done before calling
        #     schedule_tasks_spt.
        if len(available) == 0:
            # YOUR CODE HERE (raise an exception with a helpful message)
            pass

        # ==============================================
        # TODO 3.3: Build tuple keys for sorting
        # ==============================================
        # Requirement:
        #   - task_time_tuple must align with `available`
        #   - Each element should be a tuple: (times[task], task)
        #     so sorting enforces:
        #       1) shortest processing time first
        #       2) lexicographic task name tie-break
        task_time_tuple = []
        # YOUR CODE HERE

        # ==============================================
        # TODO 3.4: Sort available tasks using insertion sort
        # ==============================================
        # Important:
        #   - You MUST call insertion_sort_by_tuples from here.
        insertion_sort_by_tuples(available, task_time_tuple)

        # ==============================================
        # TODO 3.5: Pick next task and append to order
        # ==============================================
        # After sorting, the best choice is the first task.
        pick = None
        # YOUR CODE HERE (set pick and append to order)

        # ==============================================
        # TODO 3.6: Update scheduling state
        # ==============================================
        # Updates required:
        #   - scheduled_set
        #   - current_time increases by pick's processing time (0 if missing)
        #   - append current_time to finish_times
        # YOUR CODE HERE


    # ==================================================
    # TODO 4: Return final outputs
    # ==================================================


    return order, finish_times


def validate_order(order, prereqs):
    """Verify prerequisites are respected."""
    # YOUR CODE HERE
    return True


# ---- Example usage ----
def initialize(path):
    prereqs = {}
    times = {}
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) < 2:
                raise ValueError("Each line must be: TASK TIME [PREREQ ...]")
            task = parts[0]
            time = int(parts[1])
            pres = parts[2:]
            add_task(prereqs, times, task, pres, time)
    return prereqs, times


def main(filename):
    prereqs, times = initialize(filename)

    if has_cycle(prereqs):
        return "IMPOSSIBLE"

    order, _finish = schedule_tasks_spt(prereqs, times)
    return " ".join(order)


