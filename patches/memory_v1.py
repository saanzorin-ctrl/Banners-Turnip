#!/usr/bin/env python3

from pathlib import Path
import sys

p = Path("src/freedreno/vulkan/tu_device.cc")
s = p.read_text()

old = """   const float percent = 0.9f;

   return vk_physical_device_heap_budget_from_system(&physical_device->vk,
                                                     percent, heap_size,
                                                     heap_used);"""

new = """   /* Memory V1: conservative budget for shared mobile RAM. */
   const float percent = 0.65f;

   const uint64_t memory_v1_cap =
      4ULL * 1024ULL * 1024ULL * 1024ULL;

   uint64_t budget =
      vk_physical_device_heap_budget_from_system(
         &physical_device->vk,
         percent, heap_size, heap_used);

   budget = MIN2(budget, memory_v1_cap);
   budget = MAX2(budget, heap_used);

   return MIN2(budget, heap_size);"""

if s.count(old) != 1:
    sys.exit("ERROR: unexpected Mesa source")

p.write_text(s.replace(old, new, 1))

print("Memory V1 applied successfully")
print("Dynamic budget: 65 percent")
print("Target budget ceiling: 4096 MiB")
print("Original heap preserved")
