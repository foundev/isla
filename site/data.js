// Isla Bochinche: content tables
const GOODS={
 maize:{n:'Maize',p:13,food:1,c:'#f3c33c'},banana:{n:'Bananas',p:24,food:1,c:'#ffe14d'},fish:{n:'Fish',p:20,food:1,c:'#9fd3e0'},
 sugar:{n:'Sugar cane',p:36,c:'#c7e08a'},tobacco:{n:'Tobacco',p:50,c:'#a8763c'},coffee:{n:'Coffee',p:56,c:'#8a4b2c'},
 logs:{n:'Timber',p:22,c:'#b98a4e'},ore:{n:'Copper ore',p:54,c:'#d2693c'},rum:{n:'Rum',p:125,c:'#e08a3a'},cigars:{n:'Cigars',p:185,c:'#8c5a34'}};
const CROPS=['maize','banana','sugar','tobacco','coffee'];
const CATS=[['homes','Homes'],['land','Land and sea'],['industry','Industry'],['care','Services'],['fun','Leisure'],['state','State'],['pretty','Beauty']];
// n footprint, jobs, wage, edu needed, up = upkeep per month, q = quality
const BLD={
 palace:{name:'Government House',n:5,cost:0,jobs:2,wage:14,up:20,beauty:6,d:'Your residence, your office and the only balcony on the island worth speaking from.'},
 dock:{name:'Harbour',n:4,cost:0,jobs:3,wage:9,up:10,d:'Freighters call every three months and buy everything stacked on the quay.'},
 depot:{name:"Hauliers' depot",n:2,cat:'state',cost:700,jobs:5,wage:9,up:4,d:'Hauliers push goods from farms to factories, markets and the harbour. Too few of them and crops rot in the yard.'},
 yard:{name:"Builders' yard",n:2,cat:'state',cost:700,jobs:4,wage:10,up:4,d:'Builders walk to every site you mark out. More builders, faster work.'},
 shack:{name:'Shack',n:1,cost:0,cap:3,q:14,beauty:-4,auto:1,d:'Put up overnight by people with nowhere else to sleep.'},
 house:{name:'Cottage',n:2,cat:'homes',cost:500,cap:5,q:64,rent:2,up:1,beauty:2,d:'Painted stucco, a porch and a small garden. Sleeps five.'},
 tenement:{name:'Apartment block',n:3,cat:'homes',cost:1700,cap:18,q:47,rent:1.5,up:6,beauty:-1,d:'Three floors around one stairwell. Sleeps eighteen, comfortably enough.'},
 farm:{name:'Farm',n:2,cat:'land',cost:650,jobs:4,wage:8,up:2,d:'Claims open ground around it as fields. Pick a crop that suits the soil.'},
 wharf:{name:"Fishermen's wharf",n:2,cat:'land',cost:750,jobs:4,wage:8,up:3,out:'fish',rate:.17,coast:1,d:'Must stand at the water. Feeds people and sells the surplus.'},
 logging:{name:'Timber camp',n:2,cat:'land',cost:600,jobs:3,wage:8,up:2,beauty:-3,d:'Fells the trees nearby. The forest grows back, slowly.'},
 mine:{name:'Copper mine',n:3,cat:'land',cost:2200,jobs:6,wage:10,up:10,out:'ore',rate:.105,beauty:-8,pol:8,ore:1,d:'Must be close to a copper seam. Good money and bad air.'},
 distillery:{name:'Rum distillery',n:3,cat:'industry',cost:4200,jobs:6,wage:11,up:16,in:'sugar',out:'rum',rate:.075,beauty:-4,pol:5,d:'Two loads of cane become one of rum, worth nearly four.',smoke:[-.95,.95,2.7]},
 cigar:{name:'Cigar factory',n:3,cat:'industry',cost:4800,jobs:8,wage:11,up:14,in:'tobacco',out:'cigars',rate:.055,pol:1,d:'Rolled by hand while someone reads novels aloud from the platform.'},
 market:{name:'Market',n:2,cat:'care',cost:600,jobs:2,wage:8,up:3,svc:'food',cap:6,q:80,d:'Hauliers stock it from the farms, so people eat close to home.'},
 church:{name:'Church',n:3,cat:'care',cost:2100,jobs:2,wage:11,up:6,svc:'faith',cap:7,q:85,beauty:5,d:'Father Anselmo asks for one the day you land. He will not stop asking.'},
 clinic:{name:'Clinic',n:2,cat:'care',cost:1800,jobs:2,wage:18,edu:1,up:10,svc:'health',cap:5,q:85,d:'Needs schooled staff. Keeps people well and lets them live longer.'},
 school:{name:'School',n:3,cat:'care',cost:2300,jobs:2,wage:17,edu:1,up:8,svc:'school',cap:9,q:85,beauty:2,d:'Children who attend grow up able to take skilled work.'},
 cantina:{name:'Cantina',n:2,cat:'fun',cost:750,jobs:2,wage:8,up:3,svc:'fun',cap:6,q:62,fee:1,d:'Dominoes, a radio, and opinions about you.'},
 theatre:{name:'Picture house',n:3,cat:'fun',cost:3000,jobs:3,wage:11,up:12,svc:'fun',cap:12,q:95,fee:2.5,beauty:3,d:'Two showings a night. The newsreel is yours to edit.'},
 hotel:{name:'Grand hotel',n:3,cat:'fun',cost:6500,jobs:6,wage:11,up:24,rooms:14,rate:11,beauty:3,d:'Fourteen rooms and a pool. Visitors pay for beauty and expect quiet streets.'},
 bungalow:{name:'Beach cabins',n:2,cat:'fun',cost:1300,jobs:2,wage:9,up:5,rooms:4,rate:15,coast:1,beauty:2,d:'Thatched cabins that must stand by the sea. Four guests who pay well.'},
 police:{name:'Police post',n:2,cat:'state',cost:1300,jobs:3,wage:12,up:6,sec:1,d:'Brings crime down. Liberty dips a little too.'},
 garrison:{name:'Garrison',n:3,cat:'state',cost:2800,jobs:6,wage:12,up:14,sec:1.6,d:'Soldiers who will hold the road when rebels come down it. Pay them properly.'},
 radio:{name:'Radio station',n:2,cat:'state',cost:2600,jobs:2,wage:18,edu:1,up:12,d:'Radio Bochinche. Everyone listens, and everyone thinks slightly better of you.'},
 plaza:{name:'Fountain square',n:2,cat:'pretty',cost:700,up:2,beauty:16,svc:'fun',cap:4,q:40,free:1,d:'Benches, flowers and falling water. Free to all.'},
 garden:{name:'Flower garden',n:1,cat:'pretty',cost:80,up:.5,beauty:7,d:'Hibiscus, mostly.'},
 statue:{name:'Statue',n:1,cat:'pretty',cost:450,beauty:9,d:'A bronze of you, somewhat taller than you.'}};
const FAC=[
 {k:'growers',n:"Growers' Union",who:'Tomasa Quiñones',o:'woman',c:'#7fb53f',cares:'Full plates and decent homes'},
 {k:'harbour',n:'Harbour Club',who:'Evaristo Peña',o:'gent',c:'#ffb72e',cares:'Exports, factories and hotels'},
 {k:'parish',n:'Parish of Santa Marea',who:'Father Anselmo',o:'priest',c:'#d9d2f0',cares:'Churches with staff in them'},
 {k:'garrison',n:'Old Garrison',who:'Major Olmedo',o:'soldier',c:'#b98f5a',cares:'Soldiers, well paid'},
 {k:'lamplight',n:'Lamplight Circle',who:'Inés Valcárcel',o:'woman2',c:'#6fc7d4',cares:'Schools and free speech'},
 {k:'mangrove',n:'Mangrove Society',who:'Old Benicio',o:'farmer',c:'#3fae7a',cares:'Trees, clean air and gardens'}];
const TRAITS=[
 {k:'farmer',n:'Raised on a farm',d:'Crops yield a quarter more. The Growers’ Union trusts you.',o:'farmer'},
 {k:'trader',n:'Ran a shipping office',d:'Export prices are 12% better. The Harbour Club trusts you.',o:'gent'},
 {k:'teacher',n:'Taught school',d:'Schooling is quicker and people start out thinking well of you.',o:'woman2'},
 {k:'officer',n:'Served in the garrison',d:'Soldiers count double. Liberty starts lower.',o:'soldier'}];
const SCN=[
 {k:'years',n:'Twenty years',d:'Hold office from 1952 to 1972. Elections every four years.',goal:'Still in office in January 1972'},
 {k:'rum',n:'The rum fortune',d:'Sell $60,000 of rum and cigars before 1966.',goal:'Sell $60,000 of rum and cigars by 1966'},
 {k:'garden',n:'A good place to live',d:'Reach 130 people with happiness at 65 before 1968.',goal:'130 people at happiness 65 by 1968'},
 {k:'free',n:'Open island',d:'No deadline, and a fuller treasury.',goal:'No goal. Build what you like'}];
const DEC=[
 {k:'bread',n:'Free meals',mo:1,d:'Everyone eats for nothing. Food needs fall more slowly.',cost:'$2 a person each month'},
 {k:'literacy',n:'Evening classes',mo:1,d:'A few working adults become schooled each year.',cost:'$70 a month'},
 {k:'curfew',n:'Curfew',mo:1,d:'Crime falls sharply. So does liberty.',cost:'$30 a month'},
 {k:'forest',n:'Protect the forest',mo:1,d:'Timber camps stop felling. The Mangrove Society is delighted.',cost:'Free'},
 {k:'closed',n:'Close the harbour to newcomers',mo:1,d:'No immigration while this stands.',cost:'Free'},
 {k:'taxes',n:'Export duty waived',mo:1,d:'You earn 15% less on exports. The Harbour Club warms to you.',cost:'15% of exports'},
 {k:'carnival',n:'Hold a carnival',one:1800,cd:18,d:'Three days of drums. Everyone’s spirits rise.'},
 {k:'raise',n:'Raise every wage',one:0,cd:12,d:'All wages up 15%, from today.'},
 {k:'cut',n:'Cut every wage',one:0,cd:12,d:'All wages down 15%. It will be noticed.'},
 {k:'north',n:'Dinner with the Northern Union',one:900,cd:14,d:'The North sends more aid. The East sulks.'},
 {k:'east',n:'Tour of the Eastern Bloc',one:900,cd:14,d:'The East sends more aid. The North sulks.'},
 {k:'amnesty',n:'Amnesty for rebels',one:1200,cd:30,d:'Some come home. The Old Garrison objects.'},
 {k:'slush',n:'Private rainy-day fund',one:1000,cd:6,d:'Move $1,000 to an account abroad. Counts toward your score; people talk.'}];
const NAMES_M='Aurelio,Basilio,Cándido,Demetrio,Eladio,Fulgencio,Gaspar,Horacio,Isidro,Jacinto,Leandro,Macario,Nicanor,Octavio,Porfirio,Ramiro,Saturnino,Teófilo,Ulises,Zacarías,Abel,Rufino,Hilario,Celso'.split(',');
const NAMES_F='Amparo,Brígida,Caridad,Dolores,Elvira,Fidelia,Graciela,Herminia,Imelda,Josefa,Leonor,Milagros,Nieves,Otilia,Paloma,Remedios,Soledad,Trinidad,Ursula,Violeta,Zoraida,Belén,Casilda,Rosaura'.split(',');
const SURN='Alcázar,Barrios,Cepeda,Duarte,Escobedo,Fajardo,Galíndez,Hinojosa,Iriarte,Jaramillo,Lozada,Manrique,Navarrete,Olivares,Pastrana,Quintero,Robledo,Salcedo,Tejada,Urrutia,Villalba,Zambrano,Arocha,Montero'.split(',');
// choice events: cond, title, text, options [label, effect(G), result]
const EVENTS=[
 {k:'film',t:'A film crew writes ahead',o:'gent',x:'A director wants the harbour for a pirate picture. He offers $2,000 and asks that the streets be empty for a week.',opt:[['Take the money',g=>{g.money+=2000;mood(-4)},'The harbour was closed for a week. The parrot got top billing.'],['Only if islanders are the extras',g=>{g.money+=700;mood(6)},'Half the island is in the crowd scene. They will mention it forever.'],['Decline',g=>fac('mangrove',5),'The mangroves stay undisturbed.']]},
 {k:'smug',t:'Boats without lights',o:'hauler',x:'Fishermen report boats landing crates at night on the north beach. The captain sends you an envelope with $1,500 in it.',opt:[['Keep the envelope',g=>{g.money+=1500;g.crimeMod+=12},'You saw nothing. So did everyone else, in detail.'],['Send the police',g=>{g.crimeMod-=6;fac('garrison',6)},'Eleven crates of nylon stockings, now evidence.'],['Tax the crates',g=>{g.money+=600;fac('harbour',5)},'It is the most honest smuggling in the Caribbean.']]},
 {k:'doctor',t:'A ship’s doctor stays behind',o:'gent',x:'She missed her ship on purpose. She would work here if someone paid for her instruments.',opt:[['Pay $400',g=>{g.money-=400;expert(1);need('health',15)},'She has already lectured you about salt.'],['Wish her a good voyage',g=>{},'She left on the next freighter.']]},
 {k:'mural',t:'Someone has painted a wall',o:'woman2',x:'A mural has appeared near the harbour. You are in it. You are a pelican.',opt:[['Leave it up',g=>{g.liberty+=7;fac('lamplight',7)},'It is a good likeness of a pelican.'],['Paint it over',g=>{g.liberty-=6;fac('lamplight',-8);fac('garrison',4)},'A second pelican appeared by morning.']]},
 {k:'price',t:'A blight abroad',o:'gent',x:'Another island has lost its harvest. Buyers are cabling every hour.',opt:[['Hold out for a high price',g=>{for(const k of['coffee','tobacco','sugar'])g.price[k]*=1.45},'Coffee, tobacco and sugar prices jumped.'],['Sell fairly, and say so',g=>{for(const k of['coffee','tobacco','sugar'])g.price[k]*=1.15;g.rel.n+=8;g.rel.e+=8},'Both embassies sent fruit baskets.']]},
 {k:'game',t:'The baseball question',o:'worker',x:'The harbour nine want to play the garrison nine on Sunday morning. Father Anselmo points out what else happens on Sunday morning.',opt:[['Play ball',g=>{mood(7);fac('parish',-7)},'Harbour 6, Garrison 5. Mass was brief.'],['Sunday is for church',g=>{need('faith',18);fac('parish',8);mood(-3)},'The sermon concerned gambling.'],['Play after lunch, and buy the beer ($300)',g=>{g.money-=300;mood(8);fac('parish',3)},'A diplomatic triumph, by your standards.']]},
 {k:'survey',t:'Men with tripods',o:'tourist',x:'The Northern Union would like to measure the island for "weather purposes". They would pay $2,500.',opt:[['Let them measure',g=>{g.money+=2500;g.rel.n+=12;g.rel.e-=14},'They have measured everything but the weather.'],['Send them home',g=>{g.rel.n-=10;g.rel.e+=8;mood(3)},'They left a tripod. Goats use it.']]},
 {k:'tractor',t:'A gift of tractors',o:'worker',x:'The Eastern Bloc has sent four tractors and a photographer.',opt:[['Pose on the tractor',g=>{g.rel.e+=12;g.rel.n-=10;for(const b of g.B)if(b.k=='farm'&&b.done)addStock(b,b.crop,8)},'The harvest came in early. The photograph came out badly.'],['Sell them',g=>{g.money+=1600;g.rel.e-=12},'The photographer was not included in the price.']]},
 {k:'pig',t:'The pig on the runway',o:'farmer',x:'The island has no runway. It does have a pig, named Ministro, asleep in the main road. Its owner will not have it moved.',opt:[['Go around the pig',g=>mood(4),'Traffic now goes around the pig.'],['Appoint it to the cabinet',g=>{mood(6);fac('garrison',-4);fac('lamplight',4)},'Ministro is now Minister of Roads. Attendance: perfect.']]}];
