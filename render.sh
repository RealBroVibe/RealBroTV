set -eu
cd branding
resvg icon.svg icon.png
resvg -w 192 icon.svg launcher.png
sed -e 's/<rect .*/<g transform="translate(128 128) scale(0.5)">/' -e 's@</svg>@</g></svg>@' icon.svg | resvg -w 432 - foreground.png
sed -e 's/1024" height="1024" viewBox="0 0 512 512/1280" height="720" viewBox="0 0 1280 720/' -e 's/<rect .*/<rect width="1280" height="720" fill="#68C9FF"\/><g transform="translate(282 2) scale(1.4)">/' -e 's@</svg>@</g></svg>@' icon.svg | resvg - banner.png
