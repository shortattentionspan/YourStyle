import re
p='/tmp/claude-0/s/257296309176/scratchpad/xn/src/c/main.c';s=open(p).read()
h='static void dot_update_proc(Layer *layer, GContext *ctx) {\n';assert s.count(h)==1
s=s.replace(h,'''// events: 1 sunrise, 2 sunset, 3 both in one
static void sun_mark(GContext *ctx, GPoint o, int events) {
  const GColor rise = PBL_IF_COLOR_ELSE(GColorYellow, GColorWhite), set = PBL_IF_COLOR_ELSE(GColorRed, GColorBlack);
  const GRect box = GRect(o.x - 6, o.y - 6, 13, 13);
  graphics_context_set_antialiased(ctx, false);
  graphics_context_set_stroke_width(ctx, 1);
  graphics_context_set_stroke_color(ctx, GColorBlack);
  graphics_context_set_fill_color(ctx, events & 1 ? rise : set);
  graphics_fill_radial(ctx, box, GOvalScaleModeFitCircle, 7, DEG_TO_TRIGANGLE(-90), DEG_TO_TRIGANGLE(90));
  if( events == 3 ) {
    graphics_context_set_fill_color(ctx, set);
    graphics_fill_radial(ctx, box, GOvalScaleModeFitCircle, 7, DEG_TO_TRIGANGLE(0), DEG_TO_TRIGANGLE(90));
  }
  graphics_draw_arc(ctx, box, GOvalScaleModeFitCircle, DEG_TO_TRIGANGLE(-90), DEG_TO_TRIGANGLE(90));
  graphics_draw_line(ctx, GPoint(o.x - 9, o.y), GPoint(o.x + 9, o.y));
  for( int side = -1; side <= 1; side += 2 ) graphics_draw_line(ctx, GPoint(o.x + side * 7, o.y - 5), GPoint(o.x + side * 9, o.y - 6));
  if( events == 2 ) graphics_draw_line(ctx, GPoint(o.x, o.y - 8), GPoint(o.x, o.y - 10));
  for( int i = 0; i < 4; i++ ) {
    if( events & 1 ) graphics_draw_line(ctx, GPoint(o.x - i, o.y - 12 + i), GPoint(o.x + i, o.y - 12 + i));
    if( events & 2 ) graphics_draw_line(ctx, GPoint(o.x - i, o.y + 6 - i), GPoint(o.x + i, o.y + 6 - i));
  }
  graphics_context_set_antialiased(ctx, true);
}
static GPoint sun_point(GPoint center, GRect bounds, int minutes, int radius) {
  return mark_point(center, bounds, DEG_TO_TRIGANGLE(dial_deg(minutes % 720 / 2)), radius, false);
}
'''+h)
i=s.index('  // moon phase\n',s.index(h))
s=s[:i]+'''  const int v = notif_count, T = 7 * 60 + 15;
  if( v == 1 || v == 2 || v == 6 ) {
    sun_mark(ctx, sun_point(center, bounds, v == 1 ? 7 * 60 + 12 : T, 74), 1);
    sun_mark(ctx, sun_point(center, bounds, v == 1 ? 5 * 60 + 42 : v == 2 ? T + 5 : T + 20, 74), 2);
  } else if( v == 3 ) {
    sun_mark(ctx, sun_point(center, bounds, T - 14, 74), 1);
    sun_mark(ctx, sun_point(center, bounds, T + 5 + 14, 74), 2);
  } else if( v == 4 ) {
    sun_mark(ctx, sun_point(center, bounds, T, 74), 1);
    sun_mark(ctx, sun_point(center, bounds, T + 5, 50), 2);
  } else if( v == 5 ) {
    sun_mark(ctx, sun_point(center, bounds, T + 2, 74), 3);
  }

'''+s[i:]
s,n=re.subn(r'(  int hourdeg = \(hour\*30\)\+\(min\*5/10\);)',r'  hour = 10; min = 10;\n\1',s);assert n==1
open(p,'w').write(s)
