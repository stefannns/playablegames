/** Build the self-contained Italian FYP host; game resources stay in public/. */
import {build} from 'vite';
import {copyFile,mkdir} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
const root=fileURLToPath(new URL('../',import.meta.url));
process.env.VITE_MINITT_RESOURCE_CDN_BASE='';
await build({root,configFile:path.join(root,'vite.config.ts'),publicDir:false,
  build:{outDir:path.resolve(root,'../fyp-build'),emptyOutDir:true}});
const output=path.resolve(root,'../fyp-build');
await mkdir(output,{recursive:true});
for(const name of ['favicon.svg','apple-touch-icon.png','pwa-512x512.png']){
 await copyFile(path.join(root,'public',name),path.join(output,name)).catch(error=>{if(error.code!=='ENOENT')throw error;});
}
