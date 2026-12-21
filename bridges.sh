set -e
for bbox in 391600,5818900,392500,5819650 392600,5816800,393600,5817600; do
curl -fsSL --retry 2 "https://gdi.berlin.de/services/wfs/detailnetz?service=WFS&version=2.0.0&request=GetFeature&typeNames=detailnetz:b_bauwerke&outputFormat=application/json&bbox=$bbox,EPSG:25833" > "b-${bbox%%,*}.json"
done
