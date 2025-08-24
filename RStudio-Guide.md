rstudio server는 R의 경로를 /etc/rstudio/rserver.conf에 설정합니다. rig로 버전관리하는 것이 rstudio server에 연계되게 할려면

``` bash
rsession-which-r=/usr/local/bin/R
```

추가하면 됩니다.
