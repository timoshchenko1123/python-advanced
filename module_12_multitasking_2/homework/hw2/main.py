import subprocess


def process_count(username):
    ps = subprocess.Popen(['ps', '-u', username], stdout=subprocess.PIPE)
    ws = subprocess.Popen(['wc','-l'], stdin=ps.stdout, stdout=subprocess.PIPE)

    ps.stdout.close()
    output = ws.communicate()[0]

    return int(output.strip()) - 1

def get_mem(pid):
    expended_memory = subprocess.Popen(['ps', '-o', '%mem', '-p', str(pid)], stdout=subprocess.PIPE)
    output = expended_memory.communicate()[0].decode().strip()
    lines = output.split('\n')
    if len(lines) < 2:
        return 0.0

    value = float(lines[-1].strip())
    return value

def get_child(root_pid):
    pids = subprocess.Popen(['pgrep', '-P', str(root_pid)], stdout=subprocess.PIPE)
    return pids.communicate()[0].decode().strip()

def total_memory_usage(root_pid: int):
    total_mem_usage = get_mem(root_pid)

    child_pids = get_child(root_pid)
    for pid in child_pids.split('\n'):
        if pid:
            total_mem_usage += total_memory_usage(int(pid))

    return total_mem_usage


if __name__ == "__main__":
    cnt_processes = process_count('timoshchenko_pavel')
    print(f"Количество процессов: {cnt_processes}")

    result = total_memory_usage(1)
    print(round(result, 2))