# Paradigm icon set: single source of truth.
# Rules: 24x24 grid, content inside 2..22, stroke 1.75 (set on the <svg>), round caps and joins,
# colour = currentColor. Only "dots" (and the contrast half) are filled, using fill="currentColor".
D='fill="currentColor" stroke="none"'
ICONS={
 'logo':     f'<path d="M12 2.75 20.25 7.5v9L12 21.25 3.75 16.5v-9z"/><path d="M3.75 7.5 12 12.25l8.25-4.75M12 12.25v9"/><circle cx="12" cy="12.25" r="2.1" {D}/>',
 'library':  '<rect x="3.5" y="3.5" width="7" height="7" rx="1.75"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.75"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.75"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.75"/>',
 'camera':   '<path d="M8.25 6.5 9.6 4.25h4.8l1.35 2.25H19a2 2 0 0 1 2 2v9.25a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8.5a2 2 0 0 1 2-2z"/><circle cx="12" cy="13" r="3.5"/>',
 'expand':   '<path d="M3.5 8.5V5A1.5 1.5 0 0 1 5 3.5h3.5M15.5 3.5H19A1.5 1.5 0 0 1 20.5 5v3.5M20.5 15.5V19a1.5 1.5 0 0 1-1.5 1.5h-3.5M8.5 20.5H5A1.5 1.5 0 0 1 3.5 19v-3.5"/>',
 'sliders':  f'<path d="M3.5 7.5h9M18.5 7.5h2M3.5 16.5h2M11.5 16.5h9"/><circle cx="15.5" cy="7.5" r="2.5"/><circle cx="8.5" cy="16.5" r="2.5"/>',
 'chev-down':'<path d="m7 10 5 5 5-5"/>',
 'chev-left':'<path d="M14.5 6.5 9 12l5.5 5.5"/>',
 'chev-right':'<path d="M9.5 6.5 15 12l-5.5 5.5"/>',
 'close':    '<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>',
 'play':     '<path d="M8 5.25v13.5L18.5 12z"/>',
 'pause':    '<path d="M8.5 5.5v13M15.5 5.5v13"/>',
 'swap':     '<path d="M4 8.5h15.5M16 5l3.5 3.5L16 12M20 15.5H4.5M8 12l-3.5 3.5L8 19"/>',
 'eye':      f'<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r="1.1" {D}/>',
 'texture':  f'<rect x="3.5" y="3.5" width="17" height="17" rx="2.5"/><path d="M20.5 15 15 9.5 4.5 20"/><circle cx="8.75" cy="8.75" r="1.75" {D}/>',
 'lens':     f'<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.25"/><circle cx="12" cy="12" r="1.25" {D}/>',
 'light':    '<circle cx="12" cy="12" r="3.75"/><path d="M12 2.75v2M12 19.25v2M2.75 12h2M19.25 12h2M5.45 5.45l1.4 1.4M17.15 17.15l1.4 1.4M5.45 18.55l1.4-1.4M17.15 6.85l1.4-1.4"/>',
 'ruler':    '<path d="M3.5 15.5 15.5 3.5l5 5-12 12z"/><path d="M6.75 12.25 8.5 14M9.75 9.25l1.25 1.25M12.75 6.25 14.5 8"/>',
 'keyframe': f'<path d="M2.75 12h3.75M17.5 12h3.75"/><path d="M12 6.5 17.5 12 12 17.5 6.5 12z"/><circle cx="12" cy="12" r="1.5" {D}/>',
 'contrast': f'<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" {D}/>',
 'stack':    '<path d="M4 16.5V5.5a2 2 0 0 1 2-2h11"/><rect x="7.5" y="7" width="13" height="13.5" rx="2"/><path d="M14 10.5v6M11.5 14.25 14 16.75l2.5-2.5"/>',
 'info':     f'<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5"/><circle cx="12" cy="7.9" r="1.2" {D}/>',
 'torus':    '<ellipse cx="12" cy="12" rx="9" ry="5.5"/><path d="M8 11.75c1.25 1.5 6.75 1.5 8 0M9.25 12.6c1.3-.9 4.2-.9 5.5 0"/>',
 'orbit':    f'<circle cx="12" cy="12" r="3.25"/><ellipse cx="12" cy="12" rx="9.25" ry="4" transform="rotate(-25 12 12)"/><circle cx="19.6" cy="8.2" r="1.5" {D}/>',
 'tree':     '<path d="M8 15.25a4.25 4.25 0 0 1-1.9-8.05 5.75 5.75 0 0 1 11.3 1.05 3.6 3.6 0 0 1-.9 7z"/><path d="M12 21.25v-6M12 18l-2.5-2M12 17.25l2.25-1.75"/>',
 'shield':   '<path d="M12 3.25 19 6v5.25c0 4.5-2.9 8.1-7 9.5-4.1-1.4-7-5-7-9.5V6z"/><circle cx="12" cy="11.75" r="1.6" fill="currentColor" stroke="none"/>',
 'open':     '<path d="M12 15.5V4M7.5 8.5 12 4l4.5 4.5M4 14.5v3.5a2.5 2.5 0 0 0 2.5 2.5h11a2.5 2.5 0 0 0 2.5-2.5v-3.5"/>',
 'studio':   '<path d="M4.25 9.25 13.5 4.5l2.25 5.75-9.25 4.75z"/><path d="M10.75 12.75 13 20.5M9 20.5h8M18.5 5.25l2.25-1M19.5 9l2.5.25M18.25 12.75l2 1.5"/>',
 'env':      '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c-2.5 2.4-3.6 5.2-3.6 8.5s1.1 6.1 3.6 8.5M12 3.5c2.5 2.4 3.6 5.2 3.6 8.5s-1.1 6.1-3.6 8.5"/>',
 'render':   '<path d="M12 3.5 13.9 9 19.5 11l-5.6 2L12 18.5 10.1 13 4.5 11l5.6-2z"/><path d="M18.5 16.5v4M16.5 18.5h4"/>',
 'present':  '<rect x="3.5" y="5" width="17" height="14" rx="2"/><path d="M9.25 5v14M14.75 5v14M3.5 9.75h17M3.5 14.25h17"/>',
}
NAMES={'logo':'Paradigm mark','library':'Library','camera':'Export image','expand':'Full screen','sliders':'Settings','chev-down':'Menu','chev-left':'Previous','chev-right':'Next','close':'Close','play':'Play','pause':'Pause','swap':'Swap','eye':'Display','texture':'Textures','lens':'Camera','light':'Lighting','ruler':'Tools','keyframe':'Animation','contrast':'Appearance','stack':'Batch export','info':'Model','torus':'Torus sample','orbit':'Animated sample','tree':'Tree sample','shield':'Privacy','open':'Open','studio':'Studio','env':'Environment','render':'Render','present':'Present'}
SVG_ATTR='fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"'
def sprite():
    return '<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">'+''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k,v in ICONS.items())+'</svg>'
def standalone(k,size=24,color='currentColor'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" {SVG_ATTR.replace("currentColor",color)} color="{color}">{ICONS[k].replace("currentColor",color)}</svg>'
# App icon: white mark on the accent tile. Full-bleed square: iOS and Android round the corners themselves.
def app_icon(bg='#3b5bdb',fg='#ffffff',rounded=False):
    r=' rx="22"' if rounded else ''
    mark=ICONS['logo'].replace('currentColor',fg)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96"><rect width="96" height="96"{r} fill="{bg}"/>'
            f'<g transform="translate(18 18) scale(2.5)" fill="none" stroke="{fg}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{mark}</g></svg>')
