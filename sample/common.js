const T={};
T.load=async()=>{const d=await (await fetch('../data.json')).json();const C=d['列'],D=d['辞書'];const g=(r,n)=>{const v=r[C.indexOf(n)];return D[n]?D[n][v]:v};
return d['行'].map(r=>({rank:g(r,'ランク'),name:g(r,'名前'),want:g(r,'やりたいこと'),kind:g(r,'種類'),target:g(r,'対象'),field:g(r,'分野'),note:g(r,'ひとこと'),date:g(r,'日付'),url:g(r,'URL'),old:g(r,'状態')==='古い',detail:g(r,'できること詳しく')})).filter(x=>x.rank==='A'&&!x.old).map(x=>(x.s=(x.want+' '+x.name+' '+x.note+' '+x.kind+' '+x.field+' '+x.target).normalize('NFKC').toLowerCase(),x))};
T.terms=q=>q.normalize('NFKC').toLowerCase().split(/\s+/).filter(Boolean);
T.match=(items,q)=>{const ts=T.terms(q);return items.filter(x=>ts.every(t=>x.s.includes(t)))};
T.count=(items,k)=>{const m=new Map();items.forEach(x=>m.set(x[k],(m.get(x[k])||0)+1));return [...m].sort((a,b)=>b[1]-a[1])};
T.esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
T.hl=(s,q)=>{let h=T.esc(s);T.terms(q).forEach(t=>{const e=T.esc(t).replace(/[.*+?^${}()|[\]\\]/g,'\\$&');h=h.replace(new RegExp('('+e+')','ig'),'<mark>$1</mark>')});return h};
T.fmt=n=>n.toLocaleString('ja-JP');
