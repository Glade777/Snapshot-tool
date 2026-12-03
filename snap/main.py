import argparse
import psutil
import json
import os
import time

class snapshot:
    def __init__(self, i, f, n):
        self.i = i
        self.f = f
        self.n = n

    def create_snap(self):
          times = psutil.cpu_times_percent(interval=1)
          mem = psutil.virtual_memory()
          swap = psutil.swap_memory()

          snapshot = {
              "Tasks": {"%CPU": {
                          "user": times.user,
                          "system": times.system,
                          "idle": times.idle,
                      },
                      "KiB Mem": {
                          "total": mem.total,
                          "free": mem.free,
                          "used": mem.used,
                      },
                      "KiB Swap": {
                          "total": swap.total,
                          "free": swap.free,
                          "used": swap.used,
                      },
                      "Timestamp":int(time.time())}
          }

          return snapshot

    def write_snap_to_file(self, snapshot):
        with open(self.f, "a") as f:
            json.dump(snapshot, f)
            f.write("\n")

        os.system("cls")
        print(snapshot, end="\r")
        time.sleep(self.i)

    def start(self):
        for step in range(self.n):
            create_snap = self.create_snap()
            self.write_snap_to_file(create_snap)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", help="Interval between snapshots in seconds", type=int, default=30)
    parser.add_argument("-f", help="Output file name", default="snapshot.json")
    parser.add_argument("-n", help="Quantity of snapshot to output", type=int, default=20)
    args = parser.parse_args()

    monitor = snapshot(args.i, args.f, args.n)
    monitor.start()

        
if __name__ == "__main__":
    main()