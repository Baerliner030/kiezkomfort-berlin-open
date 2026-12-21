set -e
for bbox in 392100,5819280,392210,5819400 393250,5817050,393360,5817160; do
curl -fsSL --retry 2 "https://gdi.berlin.de/services/wfs/detailnetz?service=WFS&version=2.0.0&request=GetFeature&typeNames=detailnetz:c_strassenabschnitte&outputFormat=application/json&bbox=$bbox,EPSG:25833" > "s-${bbox%%,*}.json"
done
