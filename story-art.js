"use strict";
window.StoryArt={
 render(f,b,variant=0){const ink=variant?'#244d3d':'#2446e8',bg=variant?'#e5eee2':'#e7ebff',accent=variant?'#d6f28e':'#ff8868';const shapes={
 clock:'<circle cx="160" cy="117" r="65"/><path d="M160 67v12M160 155v12M111 117h12M197 117h12M160 117V85M160 117l30 19M103 63 83 44M217 63l20-19M113 174l-10 17M207 174l10 17"/>',
 counter:'<path d="M55 146h210v39H55ZM69 185v20M251 185v20M68 61h82v54H68M79 80h60M79 96h43"/><ellipse cx="202" cy="134" rx="39" ry="8"/><ellipse cx="202" cy="111" rx="30" ry="20"/><ellipse cx="202" cy="109" rx="10" ry="6"/>',
 phone:'<rect x="109" y="26" width="103" height="152" rx="13"/><path d="M138 40h46M126 72h68M126 92h54M126 113h68"/><rect x="127" y="137" width="67" height="20" rx="5"/>',
 food:'<ellipse cx="160" cy="147" rx="98" ry="20"/><ellipse cx="159" cy="107" rx="66" ry="43"/><ellipse cx="159" cy="102" rx="23" ry="14"/><path d="m120 92 5 4m4-13 5 4m48 1 4 4m10 12 5 2m-65 14 5 2m42-5 4 3M104 111c18 35 91 47 117 1"/>',
 tea:'<path d="M78 79h106v59c0 52-106 52-106 0ZM184 92h20c38 0 38 53 0 53h-20M66 181h153M117 42c-17 14 17 14 0 29M149 42c-17 14 17 14 0 29"/>',
 packaging:'<path d="M91 73h137v114H91ZM91 73l27-33h83l27 33M118 41v32M201 41v32M119 102h81M119 123h57M119 144h69"/>',
 service:'<path d="m105 43 17 31-24 23-30-17c-5 20 11 43 36 41l63 61c16 11 31-6 19-21l-59-63c2-27-17-43-42-37"/><path d="m190 42 39 39M182 50l38 39M205 27l39 39-24 23-39-39Z"/>',
 calendar:'<rect x="75" y="52" width="171" height="129" rx="8"/><path d="M75 91h171M111 38v29M210 38v29M107 117h23M151 117h23M195 117h23M107 147h23M151 147h23"/>',
 people:'<circle cx="118" cy="77" r="22"/><circle cx="203" cy="87" r="18"/><path d="M77 183v-48a41 41 0 0 1 82 0v48M168 183v-38a35 35 0 0 1 70 0v38"/>',
 typography:'<rect x="65" y="49" width="192" height="130" rx="5"/><path d="M87 77h148M87 101h120M87 126h138M87 152h88"/>',
 map:'<path d="m56 71 66-24 74 23 68-23v126l-68 25-74-25-66 25ZM122 47v126M196 70v128"/><circle cx="161" cy="111" r="17"/>',
 document:'<path d="M98 35h89l39 40v115H98ZM187 35v40h39M119 103h84M119 129h84M119 155h58"/>',
 event:'<path d="M65 74h191v110H65ZM65 74l35-34h123l33 34M99 74v110M223 74v110"/><circle cx="160" cy="126" r="28"/>',
 comparison:'<rect x="55" y="57" width="93" height="111" rx="5"/><rect x="174" y="57" width="93" height="111" rx="5"/><path d="M75 85h52M75 108h37M194 85h52M194 108h37M75 140h52M194 140h52"/>',
 product:'<rect x="102" y="61" width="118" height="117" rx="16"/><path d="M126 61V35h71v26M126 98h70M126 125h49"/>',
 question:'<path d="M69 43h181v115H143l-36 29v-29H69Z"/><path d="M145 80a20 20 0 0 1 36 8c0 14-22 14-22 29M159 136h1"/>'};
 let scene=f.scene;const literal=f.visual.toLowerCase();if(/闹钟|鬧鐘|alarm clock|clock illustration|messy alarm/.test(literal))scene='clock';else if(/柜台|櫃台|counter/.test(literal)&&!/手机|手機|mobile|phone/.test(literal))scene='counter';else if(/手机|手機|mobile interface|phone interface/.test(literal))scene='phone';if(b.flags?.no_people&&scene==='people')scene='typography';if(scene==='product'&&/茶|tea|coffee|咖啡/i.test(b.product))scene='tea';if(scene==='product'&&/早餐|贝果|貝果|bread|bagel|食|面包|麵包/i.test(b.product))scene='food';
 return `<svg class="concept-art" viewBox="0 0 320 230" role="img" aria-label="${FF.esc(FF.t('sketchNote'))}"><rect width="320" height="230" fill="${bg}"/><circle cx="276" cy="43" r="38" fill="${accent}"/><g fill="none" stroke="${ink}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">${shapes[scene]||shapes.typography}</g><rect y="211" width="320" height="19" fill="${ink}"/></svg>`;
 }
};
