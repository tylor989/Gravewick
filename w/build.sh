#!/bin/bash
# Builds index.html from v9.html plus the numbered steps. With no arguments, runs them all.
set -e
cd "$(dirname "$0")/.."
[ $# -eq 0 ] && set -- a b c d e f g h i j k l m n o p q r s t u v w x y z za zb zc zd ze zf zg zh zi zj zk zl zm zn zo zp zq zr zs zt zu zv zw zx zy zz zza zzb zzc zzd zze zzf zzg zzh zzi zzj zzk zzl zzm zzn zzo zzp zzq zzr zzs zzt zzu zzv zzw zzx zzy zzz zzza zzzb zzzc zzzd zzze zzzf
cat w/base.py $(for x in "$@"; do echo w/$x.py; done) > w/_all.py
echo "open('index.html','w').write(s)" >> w/_all.py
python3 w/_all.py
node -e "const s=require('fs').readFileSync('index.html','utf8');[...s.matchAll(/<script>([\s\S]*?)<\/script>/g)].forEach(x=>new Function(x[1]));console.log('ok',s.length)"
