# Remap Chrome's neutral darks (after gs RGB->CMYK) to K-only so small text and
# QR codes don't print as 280%+ rich black that fuzzes on misregistration.
my @map = (
  [[.737,.686,.631,.784], '0 0 0 1'],    # #14161a body ink
  [[.722,.675,.671,.882], '0 0 0 1'],    # #000 (QR modules)
  [[.714,.627,.541,.420], '0 0 0 0.8'],  # #3d4249 stat labels
  [[.455,.412,.510,.075], '0 0 0 0.5'],  # #8b8578 fine print
);
my $n = qr/(?:\d*\.\d+|\d+)/;
s{(?<![\d.])($n) ($n) ($n) ($n)(\s+[kK])\b}{
  my @v = ($1,$2,$3,$4); my $sfx = $5; my $out = $&;
  for my $m (@map) {
    my ($t,$r) = @$m; my $ok = 1;
    for my $i (0..3) { $ok = 0 if abs($v[$i]-$t->[$i]) > .006 }
    if ($ok) { $out = "$r$sfx"; last }
  }
  $out
}ge;
