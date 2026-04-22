# WaveMaker Widget Templates

All tags are paired (never self-closing). No space between tags for widgets without children.

## Basic Widgets

```xml
<wm-label name="" caption="text" nooflines=""></wm-label>

<wm-button name="" caption="text" class="btn-default" type="button" iconclass="" iconposition="left|right"></wm-button>

<wm-icon name="" iconclass="fa fa-home" iconsize="24px"></wm-icon>

<wm-picture name="" picturesource="url" resizemode="cover|contain|stretch" shape="circle|square" width="Npx" height="Npx" aspectratio="" pictureplaceholder=""></wm-picture>

<wm-anchor name="" caption="text" hyperlink="#" iconclass=""></wm-anchor>

<wm-spinner name="" caption="" iconclass="" iconsize="Npx"></wm-spinner>

<wm-message name="" caption="" title="" type="success|warning|error|info|loading" hideclose="false"></wm-message>

<wm-progress-bar name="" datavalue="75" minvalue="0" maxvalue="100" type="default|success|info|warning|danger"></wm-progress-bar>

<wm-progress-circle name="" datavalue="75" minvalue="0" maxvalue="100" title="" subtitle="" captionplacement="inside"></wm-progress-circle>

<wm-skeleton name=""><!-- children shown as skeleton --></wm-skeleton>

<wm-search name="" placeholder="Search..." dataset="" searchkey="" type="search|autocomplete" minchars="1" limit="5" iconclass="wm-sl-l sl-search" showclear="false" debouncetime="0" on-submit="handler()"></wm-search>

<wm-bottomsheet name="" showonrender="false" bottomsheetheightratio="0.3" expand="false" bottomsheetexpandedheightratio="0.5" modal="true" autoclose="outsideClick" disableswipedownclose="false">
  <!-- sheet content -->
</wm-bottomsheet>
```

## Input Widgets

```xml
<wm-text name="" placeholder="" datavalue="" floatinglabel="" maxchars="" readonly="false" required="false" type="text|email|password" on-change="handler()"></wm-text>

<wm-textarea name="" placeholder="" datavalue="" maxchars="" floatinglabel=""></wm-textarea>

<wm-number name="" placeholder="" datavalue="" minvalue="" maxvalue="" step="1"></wm-number>

<wm-currency name="" placeholder="" datavalue="" currency="USD" minvalue="" maxvalue="" step="0.01"></wm-currency>

<wm-select name="" dataset="bind:Variables.X.dataSet" datavalue="" datafield="dataValue" displayfield="dataValue" placeholder="Choose..."></wm-select>
<!-- datafield/displayfield: "dataValue" for string-list vars ({dataValue:"..."}), or specific field names for entry-list vars (e.g. datafield="id" displayfield="name"). REQUIRED — omitting causes blank widget. -->

<wm-checkbox name="" caption="Label" datavalue="" checkedvalue="true" uncheckedvalue="false"></wm-checkbox>

<wm-checkboxset name="" dataset="bind:Variables.X.dataSet" datavalue="" datafield="dataValue" displayfield="dataValue" itemsperrow="xs-1 sm-2"></wm-checkboxset>

<wm-radioset name="" dataset="bind:Variables.X.dataSet" datavalue="" datafield="dataValue" displayfield="dataValue" itemsperrow="xs-1 sm-2"></wm-radioset>

<wm-toggle name="" datavalue="" checkedvalue="true" uncheckedvalue="false" toggleIcon="false" showCheckIcon="false"></wm-toggle>

<wm-switch name="" dataset="bind:Variables.X.dataSet" datavalue="" datafield="dataValue"></wm-switch>

<wm-slider name="" datavalue="50" minvalue="0" maxvalue="100" step="1"></wm-slider>

<wm-rating name="" datavalue="" maxvalue="5" readonly="false" iconsize="Npx" showcaptions="false"></wm-rating>

<wm-date name="" datavalue="" placeholder="" datepattern="yyyy-MM-dd" mindate="" maxdate="" outputformat="yyyy-MM-dd"></wm-date>

<wm-time name="" datavalue="" placeholder="" outputformat="HH:mm:ss"></wm-time>

<wm-datetime name="" datavalue="" placeholder="" outputformat="timestamp"></wm-datetime>

<wm-chips name="" dataset="bind:Variables.X.dataSet" datafield="dataValue" displayfield="dataValue" placeholder="" searchable="true" maxsize="" selectediconclass="wm-sl-l sl-check" selectionmode="single|multiple"></wm-chips>

<wm-fileupload name="" caption="Upload" iconclass="" contenttype=""></wm-fileupload>

<wm-calendar name="" dataset="" datavalue="" eventstart="" view="month"></wm-calendar>
```

## Data Widgets

```xml
<!-- List with template (for repeated items) -->
<wm-list name="" dataset="bind:Variables.items.dataSet" direction="column|row" gap="8" itemsperrow="xs-1" navigation="Scroll|On-Demand|None" pagesize="20" on-tap="handler($event, $item)">
  <wm-listtemplate name="">
    <!-- Item template: use bind:Variables.items.dataSet[$i].field -->
  </wm-listtemplate>
</wm-list>

<!-- Card with structured content -->
<wm-card name="" title="" subheading="" iconclass="" picturesource="">
  <wm-card-content name="">
    <!-- card body -->
  </wm-card-content>
  <wm-card-footer name="">
    <!-- card footer / actions -->
  </wm-card-footer>
</wm-card>

<!-- Form with fields -->
<wm-form name="" title="" captionposition="top|left|floating" captionalign="left" method="post" dataset="bind:Variables.formData.dataSet">
  <wm-form-field name="" key="" displayname="Label" type="string|number|date" widget="text|number|select|date|radioset|checkboxset|rating|toggle|chips|currency|textarea|slider" required="false" placeholder="" dataset=""></wm-form-field>
  <wm-form-action name="" caption="Save" type="submit" class="btn-primary" iconclass=""></wm-form-action>
</wm-form>

<!-- Live form (database CRUD) -->
<wm-liveform name="" dataset="bind:Variables.liveVar.dataSet" formdata="bind:Variables.liveVar.dataSet">
  <wm-form-field name="" key="" displayname="" type="" widget=""></wm-form-field>
  <wm-form-action name="" caption="Save" class="btn-success"></wm-form-action>
</wm-liveform>
```

## Container / Layout Widgets

```xml
<!-- Auto-layout container (7 mandatory attrs + optional) -->
<wm-container name="" class="" direction="row|column" gap="N|auto" alignment="top-left|top-center|top-right|middle-left|middle-center|middle-right|bottom-left|bottom-center|bottom-right|start|center|end" width="fill|hug|Npx|N%" height="fill|hug|Npx|N%" padding="N" paddingtop="N" paddingright="N" paddingbottom="N" paddingleft="N" overflow="No scrolling|Scroll" wrap="true|false" columngap="N|auto">
  <!-- children -->
</wm-container>

<!-- Panel (collapsible section) -->
<wm-panel name="" title="" subheading="" collapsible="false" expanded="true" iconclass="">
  <wm-panel-content name=""><!-- body --></wm-panel-content>
  <wm-panel-footer name=""><!-- footer --></wm-panel-footer>
</wm-panel>

<!-- Tabs -->
<wm-tabs name="" defaultpaneindex="0" enablegestures="true">
  <wm-tabpane name="" title="Tab 1" iconclass=""><!-- content --></wm-tabpane>
  <wm-tabpane name="" title="Tab 2" iconclass=""><!-- content --></wm-tabpane>
</wm-tabs>

<!-- Accordion -->
<wm-accordion name="" defaultpaneindex="0" closeothers="true">
  <wm-accordionpane name="" title="Section" iconclass="" badgevalue="">
    <!-- content -->
  </wm-accordionpane>
</wm-accordion>

<!-- Wizard -->
<wm-wizard name="" defaultstep="0" cancelable="true" nextbtnlabel="Next" previousbtnlabel="Back" donebtnlabel="Done">
  <wm-wizardstep name="" title="Step 1" iconclass="" description="">
    <!-- step content -->
  </wm-wizardstep>
</wm-wizard>

<!-- Multi-column layout (container-based — NEVER use wm-layoutgrid/wm-gridrow/wm-gridcolumn) -->
<wm-container name="" class="" direction="row" gap="8" alignment="top-left" width="fill" height="hug">
  <wm-container name="" class="" direction="column" gap="4" alignment="top-left" width="48%" height="hug"><!-- col 1 --></wm-container>
  <wm-container name="" class="" direction="column" gap="4" alignment="top-left" width="48%" height="hug"><!-- col 2 --></wm-container>
</wm-container>

<!-- Tile -->
<wm-tile name=""><!-- content --></wm-tile>
```

## Navigation Widgets

```xml
<wm-mobile-navbar name="" title="" backbutton="true" backbuttoniconclass="wi wi-back" searchbutton="false" searchbuttoniconclass="wm-sl-l sl-search" hideonscroll="false"></wm-mobile-navbar>

<wm-mobile-tabbar name="" dataset="" itemlabel="" itemicon="" itemlink=""></wm-mobile-tabbar>

<wm-menu name="" caption="" iconclass="" dataset="" itemlabel="" itemicon="" itemlink="" animateitems="slide"></wm-menu>

<wm-popover name="" caption="" iconclass="" type="action-sheet|dropdown" autoclose="outsideClick" title="" draghandle="false">
  <!-- popover content -->
</wm-popover>

<wm-nav name="" dataset="" itemlabel="" itemlink="" itemicon="" itembadge="" type="pills"></wm-nav>
```

## Dialog Widgets

```xml
<wm-alertdialog name="" title="" message="" oktext="OK" alerttype="" iconclass=""></wm-alertdialog>

<wm-confirmdialog name="" title="" message="" oktext="Yes" canceltext="No" iconclass=""></wm-confirmdialog>

<wm-dialog name="" title="" closable="true" modal="true" iconclass="">
  <wm-dialogcontent name=""><!-- body --></wm-dialogcontent>
  <wm-dialogactions name=""><!-- buttons --></wm-dialogactions>
</wm-dialog>
```

## Advanced Widgets

```xml
<wm-carousel name="" dataset="" type="static|dynamic" animation="auto" animationinterval="3" controls="both|navs|indicators|none" enablegestures="true" stopatlast="false">
  <wm-carousel-template name="">
    <!-- slide template -->
  </wm-carousel-template>
</wm-carousel>

<wm-webview name="" src=""></wm-webview>

<wm-video name="" mp4format="" autoplay="false" controls="true" loop="false" videoposter=""></wm-video>

<wm-audio name="" mp3format="" autoplay="false" controls="true" loop="false"></wm-audio>

<wm-lottie name="" source="" autoplay="true" loop="true" speed="1"></wm-lottie>

<wm-camera name="" capturetype="IMAGE" iconclass="" caption="Camera"></wm-camera>

<wm-barcodescanner name="" barcodeformat="ALL" caption="Scan" iconclass=""></wm-barcodescanner>

<wm-login name=""></wm-login>
```

## Chart Widgets

```xml
<wm-bar-chart name="" dataset="" xaxisdatakey="" yaxisdatakey=""></wm-bar-chart>
<wm-column-chart name="" dataset="" xaxisdatakey="" yaxisdatakey=""></wm-column-chart>
<wm-line-chart name="" dataset="" xaxisdatakey="" yaxisdatakey=""></wm-line-chart>
<wm-area-chart name="" dataset="" xaxisdatakey="" yaxisdatakey=""></wm-area-chart>
<wm-pie-chart name="" dataset="" labelkey="" datakey=""></wm-pie-chart>
<wm-donut-chart name="" dataset="" labelkey="" datakey=""></wm-donut-chart>
```
