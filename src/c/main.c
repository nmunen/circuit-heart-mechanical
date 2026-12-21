#include <pebble.h>

static Window *window;
static GBitmap *dial;
static Layer *face;
static struct tm now;

static void hand(GContext *ctx, int angle, int length, int width) {
  GPoint points[] = {{0,-length},{width,-length/3},{2,9},{-2,9},{-width,-length/3}};
  GPathInfo shape = {5, points};
  GPath *path = gpath_create(&shape);
  if (!path) return;
  gpath_move_to(path, GPoint(130,130));
  gpath_rotate_to(path, angle);
  graphics_context_set_fill_color(ctx, GColorFromHEX(0x000055));
  gpath_draw_filled(ctx, path);
  gpath_destroy(path);
  points[3] = GPoint(0,9);
  shape.num_points = 4;
  path = gpath_create(&shape);
  if (!path) return;
  gpath_move_to(path, GPoint(130,130));
  gpath_rotate_to(path, angle);
  graphics_context_set_fill_color(ctx, GColorFromHEX(0x0055AA));
  gpath_draw_filled(ctx, path);
  gpath_destroy(path);
}

static void draw(Layer *layer, GContext *ctx) {
  if (dial) graphics_draw_bitmap_in_rect(ctx, dial, layer_get_bounds(layer));
  for (int i=0; i<6; ++i) {
    if (now.tm_sec & (32 >> i)) {
      graphics_context_set_fill_color(ctx, GColorFromHEX(0x55FFAA));
      graphics_fill_circle(ctx, GPoint(110+8*i,211), 2);
    }
  }
  hand(ctx, TRIG_MAX_ANGLE * ((now.tm_hour%12)*60+now.tm_min) / 720, 74, 6);
  hand(ctx, TRIG_MAX_ANGLE * now.tm_min / 60, 110, 4);
  graphics_context_set_fill_color(ctx, GColorBlack);
  graphics_fill_circle(ctx,GPoint(130,130),6);
  graphics_context_set_fill_color(ctx, GColorFromHEX(0xFFAA55));
  graphics_fill_circle(ctx,GPoint(130,130),4);
  graphics_context_set_fill_color(ctx, GColorBlack);
  graphics_fill_circle(ctx,GPoint(130,130),2);
}

static void tick(struct tm *time, TimeUnits changed) {
  now = *time;
  layer_mark_dirty(face);
}

int main(void) {
  window = window_create();
  face = window_get_root_layer(window);
  dial = gbitmap_create_with_resource(RESOURCE_ID_DIAL);
  time_t stamp = time(NULL);
  now = *localtime(&stamp);
  layer_set_update_proc(face, draw);
  window_stack_push(window, false);
  tick_timer_service_subscribe(SECOND_UNIT, tick);
  app_event_loop();
  tick_timer_service_unsubscribe();
  window_destroy(window);
  gbitmap_destroy(dial);
}
