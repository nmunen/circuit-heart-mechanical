#include <pebble.h>

static Window *window;
static GBitmap *dial;
static Layer *face;
static struct tm now;
static int size_index = 0;
static const struct {
  uint32_t resource;
  int x, step, y, radius;
} sizes[] = {
  {RESOURCE_ID_SMALL, 115, 6, 206, 2},
  {RESOURCE_ID_DIAL, 110, 8, 211, 3},
  {RESOURCE_ID_LARGE, 105, 10, 217, 4}
};

static void select_size(int index) {
  if (index < 0 || index > 2 || (dial && index == size_index)) return;
  GBitmap *next = gbitmap_create_with_resource(sizes[index].resource);
  if (!next) return;
  if (dial) gbitmap_destroy(dial);
  dial = next;
  size_index = index;
  layer_mark_dirty(face);
}

static void received(DictionaryIterator *iter, void *context) {
  Tuple *value = dict_find(iter, MESSAGE_KEY_CircuitSize);
  if (!value || (value->type != TUPLE_INT && value->type != TUPLE_UINT)) return;
  int before = size_index;
  select_size(value->value->int32);
  if (size_index != before) persist_write_int(MESSAGE_KEY_CircuitSize, size_index);
}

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
  graphics_context_set_fill_color(ctx, GColorFromHEX(0x0055FF));
  gpath_draw_filled(ctx, path);
  gpath_destroy(path);
}

static void draw(Layer *layer, GContext *ctx) {
  if (dial) graphics_draw_bitmap_in_rect(ctx, dial, layer_get_bounds(layer));
  for (int i=0; i<6; ++i) {
    if (now.tm_sec & (32 >> i)) {
      graphics_context_set_fill_color(ctx, GColorFromHEX(0x55FF55));
      graphics_fill_circle(ctx, GPoint(sizes[size_index].x + sizes[size_index].step*i,
                                       sizes[size_index].y), sizes[size_index].radius);
    }
  }
  hand(ctx, TRIG_MAX_ANGLE * ((now.tm_hour%12)*60+now.tm_min) / 720, 74, 6);
  hand(ctx, TRIG_MAX_ANGLE * now.tm_min / 60, 110, 4);
  graphics_context_set_fill_color(ctx, GColorBlack);
  graphics_fill_circle(ctx,GPoint(130,130),6);
  graphics_context_set_fill_color(ctx, GColorFromHEX(0xFFAA00));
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
  if (persist_exists(MESSAGE_KEY_CircuitSize)) select_size(persist_read_int(MESSAGE_KEY_CircuitSize));
  if (!dial) select_size(0);
  app_message_register_inbox_received(received);
  app_message_open(128, 64);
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
