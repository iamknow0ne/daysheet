#!/bin/bash
# Several days in a row, the way one plays them: midday, show, the ride at night, five in the morning, the diary, sleep. Says what the memory does.   days.sh desk 3
m=$1; n=${2:-3}; s=(); for ((d = 1; d <= n; d++)); do s+=("say:skip 12:30" wait:3 "heap:day $d noon" "say:skip 21:10" wait:4 "heap:day $d show" "say:skip 04:30" wait:9 "heap:day $d on the road" "shot:d${d}_road" "say:skip 05:03" wait:7 "shot:d${d}_diary" "say:tapn 0" wait:25 "heap:day $d slept" "say:where" "shot:d${d}_morning" "say:mem"); done
cd "$(dirname "$0")" && exec bash tour.sh $m "say:mem" "${s[@]}"
