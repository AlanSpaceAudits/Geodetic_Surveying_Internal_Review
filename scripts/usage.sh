#!/bin/sh
# Claude usage from the waybar helper: "session% weekly% reset" (session = 5-hour window)
/home/alan/.local/bin/ai-usage-bar | python3 -c "import json,sys,re;t=json.load(sys.stdin)['text'];m=re.search(r'(\d+)%/(\d+)%\s*⟳?(\S*)',t);print('session',m[1]+'%','weekly',m[2]+'%','reset',m[3])"
