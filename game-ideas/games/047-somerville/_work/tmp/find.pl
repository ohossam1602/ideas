use strict; use warnings; use JSON::PP; binmode STDOUT,":utf8";
my ($re,$ctx,$kind)=@ARGV; $ctx//=160; $kind//="";
open my $f,"<","raw.jsonl" or die; my $c=0;
while(<$f>){ my $r=eval{decode_json($_)} or next; my $t=$r->{text}//""; next if $kind && $r->{kind} ne $kind; next unless length($r->{n}//"");
 if($t=~/$re/i){ $c++; my @s; while($t=~/(.{0,$ctx}(?:$re).{0,$ctx})/gis){ my $x=$1; $x=~s/\s+/ /g; push @s,$x; last if @s>=2 }
 print "$r->{n} [$r->{date} $r->{language} h$r->{helpful}] ".join(" ... ",@s)."\n"; } }
print "== $c reviews\n";
