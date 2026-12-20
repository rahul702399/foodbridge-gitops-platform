{{- define "foodbridge.labels" -}}
app: foodbridge
app.kubernetes.io/name: foodbridge
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}
