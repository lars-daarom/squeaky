// Wereld 1, Little Town. Elk level voegt één nieuw idee toe en bouwt verder op het vorige.
// ramen: [x, hoogte, schaal]. cap: hoeveel water er in Bo past. dag: 0 ochtend, .25 middag, .5 avond, .75 nacht.
export const LEVELS=[
 {naam:'First drops',tip:'spuit',ramen:[[4.55,3.3,1.12],[7.85,3.3,1.12]],top:5.15,cap:1.5,dag:.04,bewoner:'Dot',lid:[.05,.62,.26],eend:[6.55,2.38,-1.28]},
 {naam:'Top to bottom',tip:'omlaag',ramen:[[4.55,5.25,1],[7.85,5.25,1],[4.55,3.15,1],[7.85,3.15,1]],top:6.65,cap:2.3,dag:.14,bewoner:'Gus',lid:[.05,.14,.60],eend:[8.75,7.12,-1.42]},
 {naam:'Under the awning',tip:'laag',ramen:[[4.55,5.75,1],[7.85,5.75,1],[4.55,3.1,1.1],[7.85,3.1,1.1]],top:7.15,cap:2.45,dag:.26,luifel:[[4.55,4.16],[7.85,4.16]],bewoner:'Mimi',lid:[.85,.20,.30],eend:[8.55,4.50,-1.38]},
 {naam:'Wheel power',tip:'rad',ramen:[[4.55,7.2,1],[4.55,5.15,1],[4.55,3.1,1],[7.85,6.45,1],[7.85,3.5,1.12]],top:8.55,cap:3.1,dag:.40,luik:[1,3],rad:[6.2,4.85],bewoner:'Rolf',lid:[.80,.26,.02],eend:[5.4,9.44,-1.68]},
 {naam:'Bubble trouble',tip:'zeep',ramen:[[4.55,7.35,1],[7.85,7.35,1],[4.55,5.25,1],[7.85,5.25,1],[4.55,3.15,1],[7.85,3.15,1]],top:8.75,cap:2.3,dag:.20,zeep:[[6.2,6.35]],bewoner:'Pip',lid:[.82,.50,.02],eend:[6.9,9.05,-1.30]},
 {naam:'Pesky pigeons',tip:'duif',ramen:[[4.55,7.2,1],[7.85,6.35,1.1],[4.55,5.0,1],[7.85,3.75,1.1],[4.55,2.95,1]],top:8.65,cap:3.2,dag:.10,duif:[0,3],bewoner:'Olga',lid:[.34,.10,.62],eend:[6.2,5.77,-1.52]},
 {naam:'Laundry day',tip:'was',ramen:[[4.55,6.5,1.06],[7.85,6.5,1.06],[4.55,3.5,1.06],[7.85,3.5,1.06]],top:8.1,cap:3.0,dag:.30,was:[[7.42,['trui','sok']],[4.42,['broek','trui']]],bewoner:'Fitz',lid:[.30,.60,.04],eend:[3.05,4.56,-1.13]},
 {naam:'Windy corner',tip:'wind',ramen:[[4.55,7.15,1],[7.85,7.15,1],[4.55,4.3,1.18],[7.85,4.3,1.18]],top:8.6,cap:3.0,dag:.46,wind:4.2,haan:[6.2,10.95,-2.85],bewoner:'Zeph',lid:[.10,.46,.80],eend:[8.95,3.36,-1.36]},
 {naam:'Night shift',tip:'',ramen:[[4.55,7.35,1],[7.85,7.35,1],[4.55,5.25,1],[7.85,5.25,1],[4.55,3.15,1],[7.85,3.15,1]],top:8.75,cap:3.6,dag:.70,luik:[1,2],rad:[6.2,6.3],luifel:[[7.85,4.18]],duif:[3],bewoner:'Luna',lid:[.12,.10,.40],eend:[6.2,8.46,-1.62]},
 {naam:'Grand hotel',tip:'',ramen:[[4.55,7.35,1],[7.85,7.35,1],[4.55,5.25,1],[7.85,5.25,1],[4.55,3.15,1],[7.85,3.15,1]],top:8.75,cap:3.5,dag:.34,luik:[3],rad:[6.2,4.3],was:[[4.12,['sok','broek']]],zeep:[[6.2,8.05]],duif:[1],wind:1.8,bewoner:'Baron',lid:[.70,.46,.34],eend:[6.45,7.72,-1.50]}
];
// hoeden: verdiend met spelen, nooit te koop
export const HOEDEN=[{k:'emmer',naam:'Bucket',g:0},{k:'h_feest',naam:'Party cone',g:4},{k:'h_boot',naam:'Paper boat',g:9},{k:'h_pot',naam:'Flowerpot',g:15},{k:'h_kroon',naam:'Crown',g:24},{k:'h_eend',naam:'Golden duck',e:10}];
