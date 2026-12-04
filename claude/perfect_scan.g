stat:=function(G) local c,r; r:=[];
  for c in ConjugacyClasses(G) do Add(r,[Order(Representative(c)),Size(c)]); od; return r; end;
out:=OutputTextFile("stats3.txt",false); SetPrintFormattingStatus(out,false);
it:=SimpleGroupsIterator(60,1980000);
for S in it do
  n:=Size(S); np:=NumberPerfectGroups(n);
  PrintTo("/dev/stderr", n," ",np,"\n");
  AppendTo(out,"S ",n," ",Name(S)," ",stat(S),"\n");
  if np=fail then AppendTo(out,"MISSING ",n,"\n");
  else
   for i in [1..np] do G:=PerfectGroup(IsPermGroup,n,i);
     AppendTo(out,"G ",n," ",i," ",IsSimple(G)," ",stat(G),"\n"); od;
  fi;
od;
CloseStream(out); QUIT;
