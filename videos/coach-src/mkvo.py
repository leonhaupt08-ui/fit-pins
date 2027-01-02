# prints the vidiq dialogue JSON for an episode
import json,sys;ep=json.load(open(sys.argv[1]))
sp=[{'name':k,'voiceId':c['voice']} for k,c in ep['cast'].items() if any(l['who']==k for l in ep['lines'])]
print(json.dumps({'speakers':sp,'turns':[{'speakerName':l['who'],'text':l['text']} for l in ep['lines']]}))
print(sum(len(l['text']) for l in ep['lines']),'chars',file=sys.stderr)
