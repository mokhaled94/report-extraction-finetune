# Side by side

The first 10 test examples, unselected.

## Example 1

> The left kidney is free of fibrosis. Fibrosis is absent in the right parietal lobe. Note is made of a 2 mm aneurysm involving the right middle lobe. Within the gallbladder fundus, a aneurysm measuring 5.4 cm is identified.

**Expected**

````text
[{"finding": "fibrosis", "location": "left kidney", "status": "absent", "size_mm": null}, {"finding": "fibrosis", "location": "right parietal lobe", "status": "absent", "size_mm": null}, {"finding": "aneurysm", "location": "right middle lobe", "status": "present", "size_mm": 2}, {"finding": "aneurysm", "location": "gallbladder fundus", "status": "present", "size_mm": 54}]
````

**Base**

````text
{
  "finding": {
    "location": "left kidney",
    "status": "present",
    "size_mm": 2,
    "milliamperes": 0.00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
````

**Tuned**

````text
[{"finding": "fibrosis", "location": "left kidney", "status": "absent", "size_mm": null}, {"finding": "fibrosis", "location": "right parietal lobe", "status": "present", "size_mm": null}, {"finding": "atelectomy", "location": "right middle lobe", "status": "present", "size_mm": 2}, {"finding": "atelectomy", "location": "gallbladder fundus", "status": "present", "size_mm": 54}]
````

## Example 2

> Note is made of a 1.1 cm adenoma involving the gallbladder fundus. Note is made of a 52 mm granuloma involving the right parietal lobe. Infarct is demonstrated within the T12 vertebral body. Note is made of a 2.7 cm abscess involving the right middle lobe.

**Expected**

````text
[{"finding": "adenoma", "location": "gallbladder fundus", "status": "present", "size_mm": 11}, {"finding": "granuloma", "location": "right parietal lobe", "status": "present", "size_mm": 52}, {"finding": "infarct", "location": "T12 vertebral body", "status": "present", "size_mm": null}, {"finding": "abscess", "location": "right middle lobe", "status": "present", "size_mm": 27}]
````

**Base**

````text
{
  "finding": {
    "location": {
      "cm": 1.1,
      "status": "present",
      "size_mm": 52,
      "size_mm_mm": 2.7
    },
    "status": "absent",
    "size_mm": 2.7,
    "size_mm_mm": 2.7
  },
  "status": "uncertain",
  "size_mm": 2.7,
  "size_mm_mm": 2.7
}
````

**Tuned**

````text
[{"finding": "adenoma", "location": "g gallbladder fundus", "status": "present", "size_mm": 11}, {"finding": "granuloma", "location": "right parietal lobe", "status": "present", "size_mm": 52}, {"finding": "atecate", "location": "right middle lobe", "status": "present", "size_mm": 27}]
````

## Example 3

> The pancreatic tail is free of fibrosis. Infarct is absent in the right middle lobe. Note is made of a 2.5 cm abscess involving the right parietal lobe.

**Expected**

````text
[{"finding": "fibrosis", "location": "pancreatic tail", "status": "absent", "size_mm": null}, {"finding": "infarct", "location": "right middle lobe", "status": "absent", "size_mm": null}, {"finding": "abscess", "location": "right parietal lobe", "status": "present", "size_mm": 25}]
````

**Base**

````text
{
  "finding": {
    "location": "right middle lobe",
    "status": "present",
    "size_mm": 2.5,
    "absent": false,
    "uncertain": false,
    "absent_absent": false,
    "absent_absent_absent": false,
    "absent_absent_absent_absent": false,
    "absent_absent_absent_absent_absent": false,
    "absent_absent_absent_absent_absent_absent": false,
    "absent_absent_absent_absent_absent_absent_absent": false,
    "absent_absent_absent_absent_absent_absent_absent_absent": false,
    "absent_absent_absent_absent_absent_absent_absent_absent_absent": false,
    "absent_absent_absent_absent_abs
````

**Tuned**

````text
[{"finding": "fracture", "location": "pancreatic tail", "status": "absent", "size_mm": null}, {"finding": "fibrosis", "location": "right middle lobe", "status": "absent", "size_mm": null}, {"finding": "atelectomy", "location": "right parietal lobe", "status": "present", "size_mm": 25}]
````

## Example 4

> Infarct is absent in the gallbladder fundus. Fibrosis is demonstrated within the right middle lobe.

**Expected**

````text
[{"finding": "infarct", "location": "gallbladder fundus", "status": "absent", "size_mm": null}, {"finding": "fibrosis", "location": "right middle lobe", "status": "present", "size_mm": null}]
````

**Base**

````text
{
  "finding": {
    "location": "right middle lobe",
    "status": "absent",
    "size_mm": 1.5,
    "miles": 100,
    "miles_per_hour": 10,
    "miles_per_day": 100,
    "miles_per_week": 100,
    "miles_per_month": 100,
    "miles_per_year": 100,
    "miles_per_year_per_month": 100,
    "miles_per_year_per_week": 100,
    "miles_per_year_per_month": 100,
    "miles_per_year_per_day": 100,
    "miles_per_day_per_month": 100,
    "miles_per_day_per_week": 100,
    "miles_per_day_per_month_per_year": 100,
    "miles_per_day_per_month_
````

**Tuned**

````text
[{"finding": "fasciitis", "location": "g gallbladder fundus", "status": "absent", "size_mm": null}, {"finding": "fasciitis", "location": "right middle lobe", "status": "present", "size_mm": null}]
````

## Example 5

> Findings are consistent with infarct involving the left kidney. Appearance is equivocal for fibrosis in the T12 vertebral body. Within the gallbladder fundus, a adenoma measuring 5.9 cm is identified. Fibrosis is demonstrated within the right parietal lobe.

**Expected**

````text
[{"finding": "infarct", "location": "left kidney", "status": "present", "size_mm": null}, {"finding": "fibrosis", "location": "T12 vertebral body", "status": "uncertain", "size_mm": null}, {"finding": "adenoma", "location": "gallbladder fundus", "status": "present", "size_mm": 59}, {"finding": "fibrosis", "location": "right parietal lobe", "status": "present", "size_mm": null}]
````

**Base**

````text
{
  "finding": {
    "location": "left kidney",
    "status": "present",
    "size_mm": 5.9,
    "phases": [
      {
        "id": "1",
        "name": "Fibrosis",
        "type": "fibrosis",
        "size_mm": 5.9,
        "phases": [
          {
            "id": "2",
            "name": "Fibrosis",
            "type": "fibrosis",
            "size_mm": 5.9,
            "phases": [
              {
                "id": "3",
                "name": "Fibrosis",
                "type": "fibrosis",
                "size_mm": 5.9,
                "phases": [
                  {
                  
````

**Tuned**

````text
[{"finding": "fasciitis", "location": "left kidney", "status": "present", "size_mm": null}, {"finding": "thickening", "location": "T12 vertebral body", "status": "uncertain", "size_mm": null}, {"finding": "adenoma", "location": "gallbladder fundus", "status": "present", "size_mm": 59}, {"finding": "thickening", "location": "right parietal lobe", "status": "present", "size_mm": null}]
````

## Example 6

> The right middle lobe may contain fibrosis. Appearance is equivocal for fibrosis in the left kidney. Appearance is equivocal for infarct in the pancreatic tail.

**Expected**

````text
[{"finding": "fibrosis", "location": "right middle lobe", "status": "uncertain", "size_mm": null}, {"finding": "fibrosis", "location": "left kidney", "status": "uncertain", "size_mm": null}, {"finding": "infarct", "location": "pancreatic tail", "status": "uncertain", "size_mm": null}]
````

**Base**

````text
{
  "finding": {
    "location": {
      "type": "location",
      "name": "Right middle lobe",
      "description": "The right middle lobe may contain fibrosis.",
      "status": "present",
      "size_mm": "0.00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
````

**Tuned**

````text
[{"finding": "fibrosis", "location": "right middle lobe", "status": "present", "size_mm": null}, {"finding": "fibrosis", "location": "left kidney", "status": "uncertain", "size_mm": null}, {"finding": "atelectic infarct", "location": "pancreatic tail", "status": "present", "size_mm": null}]
````

## Example 7

> Fibrosis is absent in the right parietal lobe. Note is made of a 41 mm abscess involving the left kidney. The right middle lobe may contain infarct. Within the pancreatic tail, a aneurysm measuring 48 mm is identified.

**Expected**

````text
[{"finding": "fibrosis", "location": "right parietal lobe", "status": "absent", "size_mm": null}, {"finding": "abscess", "location": "left kidney", "status": "present", "size_mm": 41}, {"finding": "infarct", "location": "right middle lobe", "status": "uncertain", "size_mm": null}, {"finding": "aneurysm", "location": "pancreatic tail", "status": "present", "size_mm": 48}]
````

**Base**

````text
{
  "finding": {
    "location": "right parietal lobe",
    "status": "absent",
    "size_mm": 41,
    "majors": [
      {
        "name": "fibrinolysis",
        "type": "absent",
        "description": "fibrosis is absent in the right parietal lobe.",
        "type_of_finding": "absent",
        "description_of_finding": "fibrosis is absent in the right parietal lobe.",
        "type_of_finding_type": "absent",
        "type_of_finding_type_of_finding": "absent",
        "type_of_finding_type_of_finding_type": "absent",
        "type_of_finding_type_of_finding_type_of_finding": "absent",
   
````

**Tuned**

````text
[{"finding": "fritis", "location": "right parietal lobe", "status": "absent", "size_mm": null}, {"finding": "atelectasis", "location": "left kidney", "status": "present", "size_mm": 41}, {"finding": "atelectasis", "location": "right middle lobe", "status": "present", "size_mm": null}, {"finding": "fasciitis", "location": "pancreatic tail", "status": "present", "size_mm": null}]
````

## Example 8

> Within the right parietal lobe, a abscess measuring 1.4 cm is identified. Appearance is equivocal for fibrosis in the pancreatic tail. Within the left kidney, a aneurysm measuring 3 mm is identified. The T12 vertebral body may contain infarct.

**Expected**

````text
[{"finding": "abscess", "location": "right parietal lobe", "status": "present", "size_mm": 14}, {"finding": "fibrosis", "location": "pancreatic tail", "status": "uncertain", "size_mm": null}, {"finding": "aneurysm", "location": "left kidney", "status": "present", "size_mm": 3}, {"finding": "infarct", "location": "T12 vertebral body", "status": "uncertain", "size_mm": null}]
````

**Base**

````text
{
  "finding": {
    "location": {
      "name": "Radiology Text",
      "description": "Within the right parietal lobe, a abscess measuring 1.4 cm is identified.",
      "type": "abscess",
      "size_mm": "1.4 cm",
      "status": "present",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      "size_mm": "0.00",
      
````

**Tuned**

````text
[{"finding": "atelectasis", "location": "right parietal lobe", "status": "present", "size_mm": 14}, {"finding": "fasciitis", "location": "pancreatic tail", "status": "uncertain", "size_mm": null}, {"finding": "atelectasis", "location": "left kidney", "status": "present", "size_mm": null}, {"finding": "aneurysm", "location": "T12 vertebral body", "status": "present", "size_mm": 3}]
````

## Example 9

> Hemorrhage is demonstrated within the left kidney.

**Expected**

````text
[{"finding": "hemorrhage", "location": "left kidney", "status": "present", "size_mm": null}]
````

**Base**

````text
{
  "finding": {
    "location": "left kidney",
    "status": "present",
    "size_mm": 10,
    "cm": 10
  },
  "status": "absent",
  "size_mm": 10
}
````

**Tuned**

````text
[{"finding": "hagemage", "location": "left kidney", "status": "demonstrated", "size_mm": null}]
````

## Example 10

> Appearance is equivocal for fibrosis in the gallbladder fundus. Findings are consistent with hemorrhage involving the left kidney.

**Expected**

````text
[{"finding": "fibrosis", "location": "gallbladder fundus", "status": "uncertain", "size_mm": null}, {"finding": "hemorrhage", "location": "left kidney", "status": "present", "size_mm": null}]
````

**Base**

````text
{
  "finding": {
    "location": {
      "type": "location",
      "name": "Gastrointestinal System",
      "description": "Gastrointestinal System",
      "type": "location",
      "name": "Gastrointestinal System",
      "description": "Gastrointestinal System",
      "type": "location",
      "name": "Gastrointestinal System",
      "description": "Gastrointestinal System",
      "type": "location",
      "name": "Gastrointestinal System",
      "description": "Gastrointestinal System",
      "type": "location",
      "name": "Gastrointestinal System",
      "description": "Gastrointestinal
````

**Tuned**

````text
[{"finding": "fibrinousiasis", "location": "gallbladder fundus", "status": "present", "size_mm": null}, {"finding": "hematological event", "location": "left kidney", "status": "present", "size_mm": null}]
````
