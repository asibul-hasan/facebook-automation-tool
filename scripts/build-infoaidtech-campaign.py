"""Render the reviewed InfoaidTech campaign without contacting any publishing API."""
import argparse
import csv
import hashlib
import html
import json
from datetime import date, datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont, ImageOps, features

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'campaigns/infoaidtech-100-days'
CAMPAIGN = 'infoaidtech-100-days'
COLORS = {'navy':'#0b1527', 'cyan':'#22d3ee', 'white':'#f8fafc', 'muted':'#b8cadc', 'ink':'#132137', 'gray':'#496076'}
LABELS = {'growth':'GROWTH & SEARCH', 'brand':'CONTENT & BRAND', 'inventory':'AIDLY · STOCK NOTES', 'operations':'AIDLY · OPERATIONS'}

def box(c,x,y,w,h,color,r=0):
    if r:c.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=color)
    else:c.rectangle((x,y,x+w,y+h),fill=color)

def text(c,value,x,y,width,size,color='white',bold=False,max_height=None):
    family='NotoSansBengali' if any('\u0980'<=ch<='\u09ff' for ch in value) else 'NotoSans'
    font_path='/usr/share/fonts/truetype/noto/'+family+'-'+('Bold' if bold else 'Regular')+'.ttf'
    while True:
        font=ImageFont.truetype(font_path,int(size),layout_engine=ImageFont.Layout.RAQM)
        lines=[]
        for paragraph in value.split('\n'):
            line=''
            for word in paragraph.split():
                candidate=(line+' '+word).strip()
                if line and c.textlength(candidate,font=font,language='bn')>width:
                    lines.append(line);line=word
                else:line=candidate
            lines.append(line)
        line_height=int(size*1.32)
        height=line_height*len(lines)
        if max_height is None or height<=max_height:break
        size-=1
        if size<18:raise ValueError('Text cannot fit: '+value)
    for i,line in enumerate(lines):
        if c.textlength(line,font=font,language='bn')>width:raise ValueError('Line overflows: '+line)
        c.text((x,y+i*line_height),line,font=font,fill=COLORS.get(color,color),language='bn')
    return height

def render(post,topic,variant,day):
    surface=Image.new('RGB',(1080,1080),COLORS['navy']);c=ImageDraw.Draw(surface)
    box(c,0,0,1080,1080,COLORS['navy']);box(c,0,0,12,1080,COLORS['cyan'])
    c.ellipse((770,-210,1290,310),fill='#10283a')
    box(c,64,58,64,64,COLORS['cyan'],18)
    text(c,'IA',77,70,50,29,'ink',True)
    text(c,'INFO AIDTECH',149,58,580,30,'white',True)
    text(c,'PRACTICAL BUSINESS NOTES',150,101,620,17,'muted')
    text(c,f'{day:03d} / 100',836,76,180,22,'cyan',True)
    box(c,64,156,952,2,'#24374d')
    text(c,LABELS[topic['pillar']],64,188,950,21,'cyan',True)
    source_art=BASE/'source-art'/f"{topic['key']}.jpg"
    if source_art.exists():
        photo=Image.open(source_art).convert('RGB')
        photo=ImageOps.fit(photo,(442,410),method=Image.Resampling.LANCZOS,centering=(0.68,0.5))
        mask=Image.new('L',photo.size,0);ImageDraw.Draw(mask).rounded_rectangle((0,0,*photo.size),radius=26,fill=255)
        surface.paste(photo,(574,224),mask)
        c=ImageDraw.Draw(surface)
        c.rounded_rectangle((573,223,1017,635),radius=27,outline='#22d3ee',width=2)
        text(c,variant['title'],64,244,472,53,'white',True,213)
        summary=variant['body'].split('।')[0]+'।'
        text(c,summary,64,472,470,24,'muted',False,145)
        box(c,64,662,952,254,COLORS['white'],28)
        text(c,'আজকের চেকলিস্ট',95,682,850,24,'gray',True)
        for i,point in enumerate(topic['points']):
            y=735+i*55
            box(c,95,y+4,34,34,'#cffafe',11)
            text(c,str(i+1),104,y+5,24,19,'ink',True)
            text(c,point,151,y,820,29,'ink',True,49)
        box(c,64,938,952,56,COLORS['cyan'],16)
        text(c,'বিষয়টি নিয়ে ইনবক্সে কথা বলুন',90,946,880,25,'ink',True,42)
    else:
        text(c,variant['title'],60,253,956,72,'white',True,220)
        summary=variant['body'].split('।')[0]+'।'
        text(c,summary,64,492,940,29,'muted',False,103)
        box(c,64,626,952,292,COLORS['white'],28)
        text(c,'আজকের চেকলিস্ট',95,648,850,24,'gray',True)
        for i,point in enumerate(topic['points']):
            y=706+i*66
            box(c,95,y+7,38,38,'#cffafe',12)
            text(c,str(i+1),106,y+9,25,21,'ink',True)
            text(c,point,156,y,820,33,'ink',True,61)
        box(c,64,946,952,52,COLORS['cyan'],16)
        text(c,'বিষয়টি নিয়ে ইনবক্সে কথা বলুন',90,953,880,25,'ink',True,40)
    text(c,'infoaidtech.net',64,1022,550,20,'muted')
    text(c,'INFO AIDTECH  /  '+topic['key'].upper(),590,1025,430,13,'muted')
    path=ROOT/post['media']['path'];path.parent.mkdir(parents=True,exist_ok=True);surface.save(path,optimize=True)
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start',type=date.fromisoformat,required=True)
    parser.add_argument('--time',type=time.fromisoformat,default=time(11,0))
    parser.add_argument('--approve',action='store_true',help='Only when the owner has authorized this campaign copy')
    args=parser.parse_args()
    if not features.check_feature('raqm'):raise RuntimeError('Pillow with HarfBuzz/RAQM is required for Bengali shaping')
    data=json.loads((BASE/'editorial.json').read_text())
    topics=data['topics'];assert len(topics)==25 and all(len(t['variants'])==4 for t in topics)
    missing_art=[topic['key'] for topic in topics if not (BASE/'source-art'/f"{topic['key']}.jpg").is_file()]
    if missing_art:raise RuntimeError('Campaign artwork incomplete: '+', '.join(missing_art))
    legacy=json.loads((ROOT/'posts.json').read_text());known={p['id'] for p in legacy}
    assert all(t['source_post_id'] in known for t in topics)
    posts=[];gallery=[];rows=[];titles=set();bodies=set()
    for phase in range(4):
        for topic in topics:
            day=len(posts)+1;v=topic['variants'][phase]
            assert v['title'] not in titles and v['body'] not in bodies
            titles.add(v['title']);bodies.add(v['body'])
            when=datetime.combine(args.start+timedelta(days=day-1),args.time,ZoneInfo('Asia/Dhaka'))
            body=v['body'].replace('। ', '।\n\n',1)
            hashtags='#InfoAidTech #AidlyPMS' if topic['pillar'] in ('operations','inventory') else '#InfoAidTech #BusinessNotes'
            message=v['title']+'\n\n'+body+'\n\n'+v['cta']+'\n\n'+hashtags
            post={'id':f'infoaidtech_100d_{day:03d}','approved':args.approve,'scheduled_at':when.isoformat(),'expires_at':(when+timedelta(days=1)).isoformat(),'timezone':'Asia/Dhaka','targets':['infoaidtech-facebook'],'message':message,'media':{'kind':'image','mime':'image/png','path':f'campaigns/{CAMPAIGN}/assets/day-{day:03d}.png','sha256':''},'metadata':{'campaign':CAMPAIGN,'day':str(day),'title':v['title'],'pillar':topic['pillar'],'source_post_ids':topic['source_post_id'],'design_system':'infoaidtech-editorial-v2','image_alt':v['title']+'। '+', '.join(topic['points']),'owner_approval':'Owner authorized daily automated campaign on 2026-12-15; publishing stays gated by handoff checks.','credential_review_required':'true' if when.date()>=date(2027,3,14) else 'false'}}
            post['media']['sha256']=render(post,topic,v,day);posts.append(post)
            row=[day,when.date().isoformat(),when.strftime('%H:%M'),'Asia/Dhaka',post['id'],topic['pillar'],v['title'],message,'assets/'+f'day-{day:03d}.png',str(args.approve).lower(),post['metadata']['credential_review_required']];rows.append(row)
            gallery.append('<article data-pillar="'+html.escape(topic['pillar'])+'"><img loading="lazy" width="1080" height="1080" src="assets/day-'+f'{day:03d}'+'.png" alt="'+html.escape(post['metadata']['image_alt'])+'"><div><span class="date">DAY '+str(day)+' · '+when.strftime('%d %b %Y')+' · 11:00 AM</span><h2>'+html.escape(v['title'])+'</h2><details><summary>Read caption</summary><p>'+html.escape(message)+'</p></details></div></article>')
    assert len(posts)==100 and len({p['scheduled_at'] for p in posts})==100
    (BASE/'content-v1.json').write_text(json.dumps({'schema_version':1,'posts':posts},ensure_ascii=False,indent=2)+'\n')
    root=json.loads((ROOT/'content-v1.json').read_text())
    root['posts']=[p for p in root['posts'] if p.get('metadata',{}).get('campaign')!=CAMPAIGN]+posts
    (ROOT/'content-v1.json').write_text(json.dumps(root,ensure_ascii=False,indent=2)+'\n')
    with (BASE/'calendar.csv').open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.writer(f,lineterminator="\n");writer.writerow(['day','date','time','timezone','id','pillar','title','caption','image','approved','credential_review_required']);writer.writerows(rows)
    style='body{margin:0;background:#edf3f8;color:#132137;font:16px system-ui,sans-serif}header{background:#0b1527;color:#f8fafc;padding:40px;position:sticky;top:0;z-index:1}h1{margin:0;font-size:28px}.note{color:#b8cadc}select{padding:10px;border-radius:6px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px;padding:32px}article{background:white;border-radius:16px;overflow:hidden;box-shadow:0 4px 20px #0b152710}img{width:100%;height:auto;display:block}article>div{padding:20px}.date{font-size:12px;color:#496076}h2{font-size:20px}p{white-space:pre-wrap;line-height:1.8}summary{cursor:pointer}'
    (BASE/'index.html').write_text('<!doctype html><html lang="bn"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Info AidTech · 100-day campaign</title><style>'+style+'</style><header><h1>Info AidTech · 100 days</h1><p class="note">'+args.start.isoformat()+' – '+rows[-1][1]+' · Daily 11:00 AM Asia/Dhaka · Owner-approved copy; publishing remains gated by engine handoff.</p><label>Topic <select id="filter"><option value="all">All 100 posts</option>'+''.join('<option>'+x+'</option>' for x in LABELS)+'</select></label></header><main>'+''.join(gallery)+'</main><script>document.getElementById("filter").onchange=function(){document.querySelectorAll("article").forEach(x=>x.hidden=this.value!=="all"&&x.dataset.pillar!==this.value)}</script></html>')
    for name,selection,cols,size in [('contact-sheet.jpg',posts,10,180),('preview.png',posts[:8],4,300)]:
        nrows=(len(selection)+cols-1)//cols;sheet=Image.new('RGB',(cols*size,nrows*(size+24)),COLORS['navy']);draw=ImageDraw.Draw(sheet)
        for i,post in enumerate(selection):
            image=Image.open(ROOT/post['media']['path']).convert('RGB').resize((size,size),Image.Resampling.LANCZOS)
            x=(i%cols)*size;y=(i//cols)*(size+24);sheet.paste(image,(x,y));draw.text((x+8,y+size+5),f"DAY {i+1:03d}",fill='white')
        sheet.save(BASE/name,quality=90)
    print(json.dumps({'posts':100,'approved':args.approve,'first':posts[0]['scheduled_at'],'last':posts[-1]['scheduled_at'],'root_posts':len(root['posts']),'credential_review_posts':sum(p['metadata']['credential_review_required']=='true' for p in posts)}))
if __name__=='__main__':main()
